"""Grey overlay regions on the tagged NREL sensor diagram (AN3–AN10)."""

from __future__ import annotations

import json
import logging
from collections import deque
from pathlib import Path

from src.gearbox_analyst.domain.constants import PROJECT_ROOT, SENSOR_IDS

logger = logging.getLogger(__name__)

SENSOR_ASSETS_DIR = PROJECT_ROOT / "docs" / "assets" / "nrel_grc_sensors"
CLEAN_DIAGRAM = SENSOR_ASSETS_DIR / "figure_05_sensor_diagram_crop.png"
TAG_DIAGRAM = SENSOR_ASSETS_DIR / "sensor_locations_tag_diagram.png"
LAYOUT_PATH = SENSOR_ASSETS_DIR / "sensor_annotation_layout.json"
GREY_INDEX_PATH = SENSOR_ASSETS_DIR / "sensor_grey_index.png"

GREY_DIFF_THRESHOLD = 30
GREY_MIN_CHANNEL = 80
GREY_MAX_CHANNEL = 220
GREY_NEUTRAL_TOLERANCE = 25
MIN_CLUSTER_PIXELS = 50

# Palette index 1..8 maps to SENSOR_IDS order.
_SENSOR_INDEX: dict[str, int] = {sid: i + 1 for i, sid in enumerate(SENSOR_IDS)}
_INDEX_SENSOR: dict[int, str] = {i + 1: sid for i, sid in enumerate(SENSOR_IDS)}


def _load_layout() -> dict:
    return json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))


def _label_center(layout: dict, sensor_id: str) -> tuple[float, float]:
    lx, ly, lw, lh = layout["sensors"][sensor_id]["label"]
    return lx + lw / 2, ly + lh / 2


def _is_grey_overlay(
    tag_px: tuple[int, int, int, int],
    clean_px: tuple[int, int, int, int],
) -> bool:
    tr, tg, tb, _ = tag_px
    cr, cg, cb, _ = clean_px
    if abs(tr - cr) + abs(tg - cg) + abs(tb - cb) <= GREY_DIFF_THRESHOLD:
        return False
    if not (GREY_MIN_CHANNEL < tr < GREY_MAX_CHANNEL):
        return False
    return abs(tr - tg) < GREY_NEUTRAL_TOLERANCE and abs(tg - tb) < GREY_NEUTRAL_TOLERANCE


def _cluster_mask(mask: list[list[bool]]) -> list[dict]:
    height = len(mask)
    width = len(mask[0]) if height else 0
    visited = [[False] * width for _ in range(height)]
    clusters: list[dict] = []

    for y in range(height):
        for x in range(width):
            if not mask[y][x] or visited[y][x]:
                continue
            queue: deque[tuple[int, int]] = deque([(x, y)])
            visited[y][x] = True
            pixels: list[tuple[int, int]] = []
            while queue:
                cx, cy = queue.popleft()
                pixels.append((cx, cy))
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = cx + dx, cy + dy
                    if (
                        0 <= nx < width
                        and 0 <= ny < height
                        and mask[ny][nx]
                        and not visited[ny][nx]
                    ):
                        visited[ny][nx] = True
                        queue.append((nx, ny))

            if len(pixels) < MIN_CLUSTER_PIXELS:
                continue
            xs = [p[0] for p in pixels]
            ys = [p[1] for p in pixels]
            clusters.append(
                {
                    "pixels": pixels,
                    "cx": sum(xs) / len(xs),
                    "cy": sum(ys) / len(ys),
                }
            )

    clusters.sort(key=lambda c: -len(c["pixels"]))
    return clusters


def _assign_clusters_to_sensors(
    clusters: list[dict],
    layout: dict,
) -> dict[str, list[tuple[int, int]]]:
    """Greedy one-to-one match: cluster centroid nearest unused label centroid."""
    pairs: list[tuple[float, int, str]] = []
    for cid, cluster in enumerate(clusters):
        for sensor_id in SENSOR_IDS:
            lcx, lcy = _label_center(layout, sensor_id)
            dist = ((cluster["cx"] - lcx) ** 2 + (cluster["cy"] - lcy) ** 2) ** 0.5
            pairs.append((dist, cid, sensor_id))

    pairs.sort(key=lambda item: item[0])
    used_clusters: set[int] = set()
    used_sensors: set[str] = set()
    assignment: dict[str, list[tuple[int, int]]] = {}

    for _dist, cid, sensor_id in pairs:
        if cid in used_clusters or sensor_id in used_sensors:
            continue
        assignment[sensor_id] = clusters[cid]["pixels"]
        used_clusters.add(cid)
        used_sensors.add(sensor_id)

    missing = [sid for sid in SENSOR_IDS if sid not in assignment]
    if missing:
        raise RuntimeError(f"Could not assign grey clusters to sensors: {missing}")

    return assignment


def build_grey_mask(
    tag_path: Path = TAG_DIAGRAM,
    clean_path: Path = CLEAN_DIAGRAM,
) -> list[list[bool]]:
    from PIL import Image

    tag = Image.open(tag_path).convert("RGBA")
    clean = Image.open(clean_path).convert("RGBA")
    if tag.size != clean.size:
        raise ValueError(f"Tag/clean size mismatch: {tag.size} vs {clean.size}")

    tag_px = tag.load()
    clean_px = clean.load()
    width, height = tag.size
    mask = [[False] * width for _ in range(height)]
    for y in range(height):
        for x in range(width):
            mask[y][x] = _is_grey_overlay(tag_px[x, y], clean_px[x, y])
    return mask


def build_sensor_pixel_map(
    tag_path: Path = TAG_DIAGRAM,
    clean_path: Path = CLEAN_DIAGRAM,
    layout_path: Path = LAYOUT_PATH,
) -> dict[str, list[tuple[int, int]]]:
    layout = json.loads(layout_path.read_text(encoding="utf-8"))
    mask = build_grey_mask(tag_path, clean_path)
    clusters = _cluster_mask(mask)
    if len(clusters) < len(SENSOR_IDS):
        raise RuntimeError(
            f"Expected at least {len(SENSOR_IDS)} grey clusters, found {len(clusters)}"
        )
    return _assign_clusters_to_sensors(clusters[: len(SENSOR_IDS)], layout)


def write_grey_index_png(
    pixel_map: dict[str, list[tuple[int, int]]],
    output_path: Path = GREY_INDEX_PATH,
    *,
    size: tuple[int, int] | None = None,
) -> Path:
    from PIL import Image

    if size is None:
        from PIL import Image as Img

        with Img.open(TAG_DIAGRAM) as tag:
            size = tag.size

    width, height = size
    # Mode L: 0 = background, 1..8 = sensor index
    data = bytearray(width * height)
    for sensor_id, pixels in pixel_map.items():
        idx = _SENSOR_INDEX[sensor_id]
        for x, y in pixels:
            data[y * width + x] = idx

    image = Image.frombytes("L", size, bytes(data))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path, format="PNG")
    return output_path


def load_sensor_pixel_map(
    *,
    tag_path: Path = TAG_DIAGRAM,
    clean_path: Path = CLEAN_DIAGRAM,
    index_path: Path = GREY_INDEX_PATH,
) -> dict[str, list[tuple[int, int]]]:
    """Load cached grey-index PNG or build from tag vs clean diff."""
    if index_path.is_file() and tag_path.is_file():
        try:
            return _pixel_map_from_index(index_path)
        except (OSError, ValueError) as exc:
            logger.warning("Failed to load %s: %s; rebuilding grey map", index_path, exc)

    if not tag_path.is_file() or not clean_path.is_file():
        raise FileNotFoundError(
            f"Need tag diagram ({tag_path}) and clean crop ({clean_path}) to build grey map"
        )

    pixel_map = build_sensor_pixel_map(tag_path, clean_path)
    write_grey_index_png(pixel_map)
    return pixel_map


def _pixel_map_from_index(index_path: Path) -> dict[str, list[tuple[int, int]]]:
    from PIL import Image

    image = Image.open(index_path).convert("L")
    px = image.load()
    width, height = image.size
    pixel_map: dict[str, list[tuple[int, int]]] = {sid: [] for sid in SENSOR_IDS}

    for y in range(height):
        for x in range(width):
            idx = px[x, y]
            if idx == 0:
                continue
            sensor_id = _INDEX_SENSOR.get(idx)
            if sensor_id is None:
                raise ValueError(f"Unknown sensor index {idx} at ({x}, {y})")
            pixel_map[sensor_id].append((x, y))

    empty = [sid for sid, pts in pixel_map.items() if not pts]
    if empty:
        raise ValueError(f"Grey index missing pixels for: {empty}")

    return pixel_map


def fill_grey_pixels(
    image,
    pixels: list[tuple[int, int]],
    fill_rgba: tuple[int, int, int, int],
) -> None:
    """Alpha-blend fill_rgba onto image at grey-region pixels only."""
    px = image.load()
    fr, fg, fb, fa = fill_rgba
    alpha = fa / 255.0
    for x, y in pixels:
        br, bg, bb, ba = px[x, y]
        nr = int(fr * alpha + br * (1 - alpha))
        ng = int(fg * alpha + bg * (1 - alpha))
        nb = int(fb * alpha + bb * (1 - alpha))
        px[x, y] = (nr, ng, nb, 255)
