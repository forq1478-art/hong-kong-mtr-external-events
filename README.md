# Hong Kong MTR External Event Dataset

Documentation and method code for an archival dataset of weather observations, warnings, news, scheduled activities and holidays used to study external influences on Hong Kong MTR ridership.

## Repository contents

- [Dataset summary](docs/statistics.md) reports aggregate counts and verification results.
- [Data dictionary](docs/data_dictionary.md) describes the archived schema.
- [Sources and methods](docs/methodology.md) covers acquisition, processing and reproducibility limits.
- [English appendix](docs/appendix.md) provides a paper-ready dataset description.
- [Data availability and rights](docs/access_and_rights.md) explains the scope of this release.
- [Temporal expansion code](scripts/temporal_generator.py) implements the offline simulation.

## Run the demonstration

From the repository root, use Python 3.11 or later. No third-party packages, credentials or network access are required.

```sh
python -B scripts/demo_temporal_expansion.py
```

The demo generates 10-minute temporal states for a fictional disruption. It displays the time offset, lifecycle stage, persistence weight and modeled impact score. The input is defined in the demo script and contains no archived record.

## Data availability

This repository publishes documentation, aggregate statistics and method code. The underlying event records, evidence text, source inventories and complete archive are held separately. The demonstration is reproducible with this repository alone. Reproducing the historical 2,300-record corpus requires the original structured inputs and the archived batch writer behavior described in the methods.
