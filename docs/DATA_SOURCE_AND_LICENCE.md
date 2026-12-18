# Dataset Sources, Attribution & Licence

This document records the provenance and reuse conditions of datasets used in the Delhi EV Charging Network & Energy Demand Analytics project.

## 1. Primary EV charging infrastructure dataset

| Field | Details |
|---|---|
| Local file used by the project | `data/raw/charging_stations.csv` |
| Dataset title | Integrated Electric Vehicle (EV) Charging Infrastructure Dataset (India) |
| Repository / record | https://zenodo.org/records/18818786 |
| DOI | https://doi.org/10.5281/zenodo.18818786 |
| Contributors listed in the record | Apurv Gupta; Harsh Mishra; Abhigyan Pandey; Vivek Raj; Vivek Kumar Thakur |
| Licence displayed by Zenodo | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| Licence text | https://creativecommons.org/licenses/by/4.0/ |
| Download/access date for this project | To be recorded by the project owner |
| Deposited file/version compared with local CSV | Not yet verified |

The Zenodo record describes geospatial locations of EV charging stations for several Indian cities, obtained by preprocessing, harmonizing and validating data from multiple sources.

### Suggested attribution

> Gupta, A., Mishra, H., Pandey, A., Raj, V., & Thakur, V. K. *Integrated Electric Vehicle (EV) Charging Infrastructure Dataset (India).* Zenodo. https://doi.org/10.5281/zenodo.18818786

### Licence notes

The Zenodo record displays **CC BY 4.0**. The licence permits sharing and adaptation, including commercial use, subject to its conditions. When reusing the dataset, provide appropriate credit, link to the licence, and indicate whether changes were made. Do not imply that the dataset contributors endorse this project.

Review the record's deposited files and accompanying notices for third-party material or additional conditions before redistributing data.

### Local dataset verification status

The Zenodo record is the source reference supplied for this project. The exact local `charging_stations.csv` file has not yet been compared with the deposited Zenodo file. The local row count, column layout and transformations should therefore not be described as an exact match until this check is completed.

## 2. Geographic boundary reference

The data-understanding notebook references the DataMeet Maps repository for Indian state and district boundary data:

- Repository: https://github.com/datameet/maps
- Referenced boundary path: `States/Admin2.shp`
- Raw file URL used in the notebook: https://raw.githubusercontent.com/datameet/maps/master/States/Admin2.shp

The exact licence and attribution requirements for the referenced boundary file must be checked against the repository's current licence and source documentation before redistribution.

## 3. Derived project datasets

The following files are derived through this project's cleaning and analysis workflow:

- Delhi-filtered and cleaned charging-station records
- Geographically validated Delhi records
- SQL analytical view and summary outputs
- Dashboard aggregations and visualizations

Derived outputs should retain appropriate source attribution and comply with the applicable source licence. Do not describe them as independently licensed unless the relevant rights have been confirmed.

## 4. Verification checklist

- [x] Record the Zenodo dataset title, record URL and DOI.
- [x] Record the contributors listed in the Zenodo record.
- [x] Record the CC BY 4.0 licence displayed by Zenodo.
- [ ] Record the date this project downloaded the dataset.
- [ ] Compare the local CSV with the deposited Zenodo file/version.
- [ ] Check deposited-file notices and any third-party material conditions.
- [ ] Verify the DataMeet boundary file's licence and attribution.
- [ ] Confirm the attribution is included wherever the dataset is reused.

## 5. Provenance note

The Zenodo record is cited as the project's dataset source reference. Exact file-level provenance remains pending until the local CSV is compared with the deposited record files.
