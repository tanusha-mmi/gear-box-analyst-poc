# NREL GRC Wind Turbine Gearbox Benchmark

(source_ids: nrel_grc_benchmark, nrel_failure_analysis_sr5000, nrel_round_robin)

## Dataset overview

The NREL Gearbox Reliability Collaborative (GRC) benchmark provides paired healthy (H1–H10) and progressively damaged (D1–D10) dynamometer recordings from a 750 kW wind-turbine gearbox. Accelerometers AN3–AN10 capture planetary, intermediate, and high-speed stages at 40 kHz for 60 seconds per file.

## Failure progression

Teardown documented seven primary damage locations (Table 5), including high-speed stage scuffing, IMS gear fretting/scuffing/polishing, and bearing overheating or assembly damage. Vibration detectability varies by failure mode and sensor placement.

## IMS intermediate stage — weak signatures

Round-robin analyst studies noted that intermediate-speed gear mesh (IMS) damage often produces **weak single-file vibration signatures** on AN6. Trend analysis across D1–D10 recordings and comparison to healthy baselines is recommended when RMS screening appears normal but damage history indicates IMS involvement.

## High-speed scuffing indicators

High-speed stage scuffing on the HS-ST gear set is associated with elevated gear mesh harmonics near 660 Hz on AN7 and sideband energy ratio (SER) growth. Envelope analysis on AN9 supports bearing defect discrimination (BPFI/BPFO) when downwind high-speed shaft bearings are implicated.

## Bearing vs gear discrimination

Gear damage tends to elevate synchronous mesh frequencies and sidebands at stage GMF. Bearing defects appear as non-synchronous peaks in envelope spectra at characteristic defect frequencies (BPFO, BPFI, BSF, FTF) for the monitored bearing catalog entry.
