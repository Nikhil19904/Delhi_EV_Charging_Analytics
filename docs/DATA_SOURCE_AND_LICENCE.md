# Dataset Sources, Attribution & Licence

This document records the provenance and reuse conditions of datasets used in the Delhi EV Charging Network & Energy Demand Analytics project.

## 1. Primary EV charging-station dataset

| Field | Status |
|---|---|
| Local file | `data/raw/charging_stations.csv` |
| Dataset description | India-wide EV charging infrastructure listings |
| Original publisher / author | **To be confirmed** |
| Original download page or URL | **To be confirmed** |
| Download / access date | **To be confirmed** |
| Dataset version or snapshot date | **To be confirmed** |
| Licence name and version | **To be confirmed** |
| Commercial-use permission | **Not yet verified** |
| Redistribution permission | **Not yet verified** |
| Required attribution wording | **To be confirmed from the original source** |

**Important:** The repository's analysis notebook loads this CSV from a local path, but the original publisher, download URL and licence are not identified in the notebook or current repository documentation. Do not assume that a publicly downloadable dataset is automatically open-licensed or may be redistributed.

Before publishing or redistributing the raw CSV, confirm the original source terms. If redistribution is not permitted, keep the raw file out of the public repository and provide a link to the original source instead.

## 2. Geographic boundary reference

The data-understanding notebook references the DataMeet Maps repository for Indian state and district boundary data:

- Repository: https://github.com/datameet/maps
- Referenced boundary path: `States/Admin2.shp`
- Raw file URL used in the notebook: https://raw.githubusercontent.com/datameet/maps/master/States/Admin2.shp

The exact licence and attribution requirements for the referenced boundary file must be checked against the repository's current licence and source documentation before redistribution. Record the licence name/version and required attribution here after verification.

## 3. Derived project datasets

The following files are derived through this project's cleaning and analysis workflow:

- Delhi-filtered and cleaned charging-station records
- Geographically validated Delhi records
- SQL analytical view and summary outputs
- Dashboard aggregations and visualizations

Derived outputs inherit relevant restrictions from their source data. Do not describe them as unrestricted or independently licensed unless the original dataset terms explicitly allow that.

## 4. Verification checklist

- [ ] Confirm the original publisher of `charging_stations.csv`.
- [ ] Record the canonical source/download URL.
- [ ] Record the date the dataset was downloaded and its version/snapshot date.
- [ ] Read the original dataset licence and terms of use.
- [ ] Confirm whether public redistribution and commercial use are permitted.
- [ ] Add the required attribution statement.
- [ ] Verify the DataMeet boundary file's licence and attribution.
- [ ] Update this document and the README with verified details.

## 5. Contact / provenance note

If the dataset was supplied by a third party, record the provider and any written permission or terms here. Do not publish private correspondence or personal contact details.
