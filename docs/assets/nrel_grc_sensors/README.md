# NREL GRC sensor location figures

Extracted from **Vibration Condition Monitoring Benchmarking Datasets** (NREL GRC gearbox benchmark PDF).

Source: `NREL_GRC_Vibration_Benchmarking_Datasets.pdf` (copy in this folder).

## Page renders (full figures)

| File | PDF page | NREL figure |
|------|----------|-------------|
| `figure_02_03_gearbox_internal_views_page3.png` | 3 | Figures 2–3 — gearbox internal layout and nomenclature |
| `figure_04_bearing_nomenclature_page5.png` | 5 | Figure 4 — bearing nomenclature and location |
| `figure_05_sensor_locations_page6.png` | 6 | Figure 5 — vibration sensor locations (AN3–AN10) |
| `figure_06_sensor_installations_page7.png` | 7 | Figure 6 + Table 3 — sensor photos and descriptions |

## Individual sensor photos

| File | Sensor | Location (from Table 3) |
|------|--------|-------------------------|
| `sensor_AN3_installation.*` | AN3 | Ring gear radial 6 o'clock |
| `sensor_AN4_installation.*` | AN4 | Ring gear radial 12 o'clock |
| `sensor_AN5_installation.*` | AN5 | LS-SH radial |
| `sensor_AN6_installation.*` | AN6 | IMS-SH radial |
| `sensor_AN7_installation.*` | AN7 | HS-SH radial |
| `sensor_AN8_installation.*` | AN8 | HS-SH upwind bearing radial |
| `sensor_AN9_installation.*` | AN9 | HS-SH downwind bearing radial |
| `sensor_AN7_to_AN10_installation_strip.*` | AN7–AN10 | Combined photo strip (Figure 6b) when not split in PDF |
| *(see page render)* | AN10 | Also visible in `figure_06_sensor_installations_page7.png` |

## Re-extract

```bash
py scripts/extract_nrel_sensor_images.py "path/to/Vibration Condition Monitoring Benchmarking Datasets.pdf"
```

Requires `pymupdf` (`py -m pip install pymupdf`).

See also `knowledge/active/sensor_locations.json` for machine-readable sensor metadata.

## Report highlighting

Investigation reports embed an annotated copy of Figure 5 (`{stem}_sensor_map_{timestamp}.png`):

- **Yellow** — alert sensors (region + label)
- **Red** — alarm sensors (region + label)
- **No overlay** — healthy/normal sensors

Overlay coordinates are in `sensor_annotation_layout.json` (reference size 1224×1584).
