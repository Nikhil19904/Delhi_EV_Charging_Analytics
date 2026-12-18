# Delhi EV Charging Network & Energy Demand Analytics

<p align="center">
  <img src="./assets/delhi-ev-readme-banner.svg" width="100%" alt="Delhi EV charging network and energy demand analytics visual banner">
</p>

<p align="center">
  <!-- <img src="./project-banner.svg" width="100%" alt="Delhi EV Charging Network and Energy Demand Analytics project banner"> -->
</p>

<p align="center">
  <strong>EV Infrastructure Intelligence Platform</strong><br>
  A data analytics portfolio project exploring Delhi's electric-vehicle charging infrastructure.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-Analysis-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql&logoColor=white" alt="MySQL">
  <img src="https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black" alt="Power BI">
  <img src="https://img.shields.io/badge/Streamlit-Interactive%20App-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
</p>

> **Project type:** Data Analytics Portfolio Project  
> **Geographic scope:** Delhi, India  
> **Primary application:** Streamlit dashboard backed by MySQL

---

## 1. Project Overview

Delhi EV Charging Network & Energy Demand Analytics explores the distribution and characteristics of electric-vehicle charging infrastructure listed across Delhi.

The project follows an end-to-end analytics workflow: data understanding and preparation, geographic validation, SQL-based analysis, business insights, and interactive dashboard development. It combines Python, MySQL, Power BI and Streamlit to make infrastructure information easier to explore and interpret.

### Important scope clarification

The current dataset contains **charging-station infrastructure listings**, not verified charging-session records. It does not provide actual electricity delivered, station utilization, revenue, customer transactions or time-based charging demand. Therefore, this project analyzes **infrastructure availability and listed technical attributes**; it does not claim to measure actual energy consumption or forecast real charging demand.

---

## 2. Business Objectives

- Understand the structure, quality and limitations of the source dataset.
- Identify and validate records relevant to Delhi.
- Explore charging infrastructure distribution across districts.
- Compare listed charging operators and networks.
- Analyze AC/DC charging-point composition and listed power capacity.
- Examine available connector, access and pricing attributes.
- Use MySQL to organize the analytical data and answer business questions.
- Present key metrics and patterns through interactive dashboards.
- Communicate findings with clear evidence and data limitations.

---

## 3. Technology Stack

| Area | Tools |
|---|---|
| Programming & data analysis | Python, Pandas, NumPy |
| Geospatial processing | GeoPandas |
| Visualization | Plotly, Matplotlib, Seaborn |
| Database & querying | MySQL |
| BI reporting | Power BI |
| Interactive web dashboard | Streamlit |
| Notebook environment | Jupyter Notebook |
| Database connectivity | mysql-connector-python |

---

## 4. Project Workflow

1. **Data understanding** — inspect the source fields, data types, coverage and quality.
2. **Data preparation** — clean, standardize and validate the records for analysis.
3. **Geospatial validation** — identify Delhi-relevant locations and review boundary-related records.
4. **MySQL analytics** — load and organize the analytical records, create queryable views and perform SQL analysis.
5. **Business insights** — investigate infrastructure distribution and summarize evidence-based observations.
6. **Dashboard development** — build interactive analytical views in Power BI and Streamlit.
7. **Reporting** — document the methodology, findings, limitations and project outputs.

---

## 5. Streamlit Dashboard

The Streamlit application provides a dark-themed interactive interface connected to MySQL.

### Dashboard sections

| Page | Analysis focus |
|---|---|
| Executive Overview | Key infrastructure metrics and overall distribution |
| Operator Analysis | Comparison of listed charging operators |
| District Analysis | District-level infrastructure distribution |
| Power Analysis | Listed charging power capacity |
| Connector Analysis | Connector types and charging-point composition |
| Access & Pricing Analysis | Available access and pricing attributes |
| Network Analysis | Comparison of listed charging networks |

Dashboard figures are calculated from the available analytical records and database view. Filters help users explore the data by relevant dimensions.

### Dashboard Preview

Explore the key pages of the interactive Streamlit dashboard. The screenshots below show the interface and sample analytical views; values reflect the available infrastructure dataset.

<table>
  <tr>
    <td width="50%"><strong>Executive Overview</strong><br><img src="streamlit_app/assets/screenshots/exective-overview.png" alt="Executive Overview dashboard" width="100%"><br><sub>High-level infrastructure KPIs and dashboard filters.</sub></td>
    <td width="50%"><strong>Connector Analysis</strong><br><img src="streamlit_app/assets/screenshots/image.png" alt="Connector Analysis dashboard" width="100%"><br><sub>Connector-type distribution and AC/DC charging-point snapshot.</sub></td>
  </tr>
  <tr>
    <td width="50%"><strong>Access & Pricing Analysis</strong><br><img src="streamlit_app/assets/screenshots/network-analysis.png" alt="Access and Pricing Analysis dashboard" width="100%"><br><sub>Access categories and available pricing information.</sub></td>
    <td width="50%"><strong>Network Analysis</strong><br><img src="streamlit_app/assets/screenshots/download.png" alt="Network Analysis dashboard" width="100%"><br><sub>Network-level listing distribution and share.</sub></td>
  </tr>
</table>

---

## 6. Repository Structure

The repository is organized by project workflow and application responsibilities.

```text
Delhi_EV_Charging_Analytics/
│
├── project-banner.svg
├── README.md
├── requirements.txt
├── .gitignore
│
├── assets/
│   └── delhi-ev-readme-banner.svg
│
├── data/
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── external/
│
├── notebooks/
│   ├── Data_Understanding.ipynb
│   ├── Business_Insights.ipynb
│   └── Business_Insights.html
│
├── sql/
│   ├── Business_analysis.sql
│   └── Backup/
│
├── reports/
│   └── Delhi_EV_Charging_Analytics_Professional_Interactive.pdf
│
└── streamlit_app/
    ├── app.py
    ├── config.py
    ├── requirements.txt
    ├── assets/
    │   └── screenshots/
    ├── components/
    │   ├── __init__.py
    │   ├── charts.py
    │   ├── kpi_cards.py
    │   └── sidebar.py
    ├── database/
    │   ├── __init__.py
    │   └── db_connection.py
    └── pages/
        ├── opearator_analysis.py
        ├── district_analysis.py
        ├── power_analysis.py
        ├── connector_analysis.py
        ├── access_pricing_analysis.py
        └── network_analysis.py
```

**Note:** The Executive Overview is implemented in the main `app.py`; the other six analytical pages are maintained as separate page modules. Dataset files and local credentials are not included in the public repository.

---

## 7. Run the Streamlit Application Locally

### Prerequisites

- Python installed
- Access to a configured MySQL database
- The project's required analytical database objects, including the `vw_delhi_core` view

### Step 1 — Clone the repository

```bash
git clone https://github.com/Nikhil19904/Delhi_EV_Charging_Analytics.git
cd Delhi_EV_Charging_Analytics
```

### Step 2 — Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv venv
.\\venv\\Scripts\\Activate.ps1
```

### Step 3 — Install application dependencies

```bash
pip install -r streamlit_app/requirements.txt
```

### Step 4 — Configure database credentials

Create a local secrets file at:

`streamlit_app/.streamlit/secrets.toml`

Add your own connection details:

```toml
[mysql]
host = "YOUR_MYSQL_HOST"
port = 3306
user = "YOUR_MYSQL_USERNAME"
password = "YOUR_MYSQL_PASSWORD"
database = "YOUR_DATABASE_NAME"
```

The key names must match the configuration used by the application. For Streamlit Community Cloud, add the corresponding values in the app's Secrets settings.

**Security:** Never commit `secrets.toml`, passwords, API keys or other credentials to GitHub. Keep local secrets separate from the repository.

### Step 5 — Start the application

Run this command from the repository root:

```bash
streamlit run streamlit_app/app.py
```

---

## 8. Dataset Sources, Attribution & Licensing

### Primary EV charging-station dataset

The primary dataset used for this project is attributed to the **India EV Charging Stations** merged dataset maintained by **Reclaim Chennai / EV Charge India**.

- **Dataset repository:** [reclaimchennai/india-ev-charging-dataset](https://github.com/reclaimchennai/india-ev-charging-dataset)
- **CSV file:** [data/charging_stations.csv](https://github.com/reclaimchennai/india-ev-charging-dataset/blob/main/data/charging_stations.csv)
- **Source documentation:** [SOURCES.md](https://github.com/reclaimchennai/india-ev-charging-dataset/blob/main/SOURCES.md)
- **Licence:** [Open Database License (ODbL) v1.0](https://github.com/reclaimchennai/india-ev-charging-dataset/blob/main/LICENSE)
- **Maintainer attribution:** EV Charge India dataset — [ev.reclaim.city](https://ev.reclaim.city), maintained by Reclaim Chennai.
- **Published snapshot described by source:** 1 December 2026; 30,601 merged station records across India.

The source repository reports 30,601 records overall and 1,070 records for NCT of Delhi. These figures match the corresponding row counts used in this project and make this the identified source for the dataset. The exact local CSV file has not been byte-for-byte compared with the upstream file, so small differences from cleaning, column selection or snapshot updates may exist.

**Attribution statement**

> EV Charge India dataset — ev.reclaim.city, maintained by Reclaim Chennai. The dataset incorporates information from MG eHUB, BESCOM EV Mithra, ChargeZone, Kia/Numocity, Ather Grid, chargeMOD, Electriva, Relux Electric, Bolt.Earth, OpenChargeMap, OpenStreetMap contributors and MeeTicket. See the upstream [SOURCES.md](https://github.com/reclaimchennai/india-ev-charging-dataset/blob/main/SOURCES.md) for source-level attribution.

**ODbL obligations:** The upstream repository publishes its merged database under ODbL v1.0. When publicly using or redistributing an adapted database, provide the required attribution, make the applicable licence clear, and comply with the ODbL share-alike requirements. Individual upstream feeds may have their own terms; consult the source-level documentation before separately redistributing source material.

### Geographic boundary reference

The data-understanding notebook also references the [DataMeet Maps repository](https://github.com/datameet/maps) for the `States/Admin2.shp` boundary reference. Check the applicable file-level licence and attribution terms before redistributing that boundary data.

For the detailed provenance record and verification notes, see [`docs/DATA_SOURCE_AND_LICENCE.md`](docs/DATA_SOURCE_AND_LICENCE.md).

## 9. Data Notes & Limitations

- The original source dataset contains 30,601 records; the Delhi subset contains 1,070 records.
- The SQL analytical core view contains 1,060 records.
- Some source attributes may be missing, incomplete or inconsistently reported.
- A listed station should not automatically be interpreted as currently operational or available to drivers.
- Listed power ratings and connector information describe infrastructure attributes; they do not represent actual electricity delivered.
- Access and pricing fields reflect the information available in the source data and may not represent current on-site conditions.
- The primary merged dataset is attributed to Reclaim Chennai / EV Charge India and published under ODbL v1.0; comply with attribution and share-alike requirements when using adapted database material.
- Individual upstream feeds and the geographic boundary reference may have separate terms; review their source-level conditions before redistributing those materials.

The analysis should be interpreted within the scope and quality of the available infrastructure data.

---

## 10. Project Deliverables

- Data understanding and business insights notebooks.
- SQL business analysis queries.
- MySQL-backed Streamlit application with seven dashboard sections.
- Interactive project report in PDF format.
- Power BI dashboard work as part of the broader analytics workflow.

---

## 11. Current Project Status

### Completed components

- [x] Repository setup and project banner
- [x] Data understanding and exploratory analysis
- [x] Delhi-focused data preparation and validation
- [x] MySQL analytical workflow and business queries
- [x] Business insights analysis
- [x] Seven-section Streamlit dashboard
- [x] Professional project report

### Remaining refinement

- [ ] Complete final Power BI page reviews and validation
- [ ] Final Streamlit UI/UX and responsive-layout review
- [ ] Performance and code-quality review
- [ ] Add final dashboard screenshots to the repository
- [ ] Final end-to-end documentation and deployment verification

---

## 12. Project Report

The detailed project report is available here:

[**View the Professional Interactive Project Report (PDF)**](reports/Delhi_EV_Charging_Analytics_Professional_Interactive.pdf)

---

## 13. Disclaimer

This is an independent data analytics learning and portfolio project. It is not an official report from the Government of Delhi, any public authority or an EV charging network operator. The observations are based on the available dataset and should not be treated as confirmation of live station status, actual charging activity or energy demand.
