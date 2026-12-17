# Delhi EV Charging Network & Energy Demand Analytics

<p align="center">
  <img src="./project-banner.svg" width="100%" alt="Delhi EV Charging Network and Energy Demand Analytics project banner">
</p>

<p align="center">
  <strong>EV Infrastructure Intelligence Platform</strong><br>
  An interactive analytics project exploring Delhi's public EV charging infrastructure.
</p>

> **Project status:** In progress  
> **Portfolio focus:** Data Analytics  
> **Primary application:** Streamlit + MySQL

## Overview

Delhi EV Charging Network & Energy Demand Analytics is a data analytics portfolio project focused on understanding the distribution and characteristics of electric-vehicle charging infrastructure in Delhi.

The project uses data preparation, Python analysis, MySQL and interactive dashboards to explore where charging locations are listed and how the available infrastructure is distributed across operators, districts, networks, connector types and power-capacity categories.

**Important scope note:** The current dataset represents charging-station infrastructure listings. It does not contain verified live charging sessions, electricity consumption, utilization, revenue or customer transaction records. Therefore, the current analysis describes infrastructure availability and listed technical attributes; it does not measure actual energy demand or station usage.

## Project Objectives

- Understand and validate the available EV charging infrastructure dataset.
- Prepare and analyze records relevant to Delhi.
- Explore geographic and district-level distribution.
- Compare listed operators and charging networks.
- Analyze AC/DC charging-point composition and listed power-capacity categories.
- Use MySQL to organize and query the analytical dataset.
- Present findings through an interactive Streamlit dashboard.
- Communicate data limitations clearly and make evidence-based observations.

## Technology Stack

| Area | Tools |
|---|---|
| Data analysis | Python, Pandas, NumPy |
| Visualization | Plotly, Matplotlib, Seaborn |
| Database | MySQL |
| Interactive dashboard | Streamlit |
| Notebooks | Jupyter Notebook |
| Database connector | mysql-connector-python |

## Streamlit Dashboard

The Streamlit application provides a dark-themed, interactive interface backed by MySQL.

### Dashboard pages

1. **Executive Overview** — infrastructure KPIs, operator and district distribution, AC/DC points, power categories, data coverage and filtered data export.
2. **Operator Analysis** — operator-level infrastructure analysis.
3. **District Analysis** — district-level distribution analysis.
4. **Power Analysis** — analysis of listed charging power capacity.
5. **Connector Analysis** — connector and charging-point analysis.
6. **Access & Pricing Analysis** — available access and pricing attributes.
7. **Network Analysis** — charging network comparisons.

The Executive Overview includes interactive district, operator and network filters. Dashboard metrics are based on the records and fields available in the MySQL view.

## Repository Structure

```text
Delhi_EV_Charging_Analytics/
├── .gitignore
├── README.md
├── project-banner.svg
├── notebooks/
│   ├── Data_Understanding.ipynb
│   ├── Business_Insights.ipynb
│   └── Business_Insights.html
└── streamlit_app/
    ├── app.py
    ├── config.py
    ├── requirements.txt
    ├── components/
    │   ├── charts.py
    │   ├── kpi_cards.py
    │   └── sidebar.py
    ├── database/
    │   └── db_connection.py
    └── pages/
        ├── opearator_analysis.py
        ├── district_analysis.py
        ├── power_analysis.py
        ├── connector_analysis.py
        ├── access_pricing_analysis.py
        └── network_analysis.py
```

Dataset files, local secrets, virtual environments and Python cache files are excluded from version control.

## Run the Streamlit Application Locally

### 1. Clone the repository

```bash
git clone https://github.com/Nikhil19904/Delhi_EV_Charging_Analytics.git
cd Delhi_EV_Charging_Analytics
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r streamlit_app/requirements.txt
```

### 4. Configure MySQL credentials

Create this local file:

`streamlit_app/.streamlit/secrets.toml`

Add your own MySQL connection values:

```toml
[mysql]
host = "YOUR_MYSQL_HOST"
port = 3306
database = "delhi_ev_analytics"
username = "YOUR_MYSQL_USERNAME"
password = "YOUR_MYSQL_PASSWORD"
```

Do not commit this file or share database credentials publicly. The application expects the MySQL database and the `vw_delhi_core` view to be prepared before it can load dashboard data.

### 5. Start the dashboard

Run from the repository root:

```bash
streamlit run streamlit_app/app.py
```

## Data, Validation & Limitations

- The analytical dashboard currently works with a Delhi core view containing approximately 1,060 records.
- The original and intermediate datasets are not included in this repository.
- Data-source attribution, redistribution rights and licensing must be verified before publishing or sharing source data.
- Missing or incomplete fields may limit some comparisons.
- Infrastructure listings should not be interpreted as proof that a station is currently operational or available.
- Listed power capacity and connector information do not establish actual electricity delivered or charging demand.

Future versions may incorporate reliable session-level or energy-consumption data, if an appropriately licensed and validated source becomes available.

## Current Project Progress

- [x] Initial repository and project banner
- [x] Data-understanding notebook
- [x] Business-insights notebook
- [x] MySQL-backed Streamlit application
- [x] Executive Overview and six analytical pages
- [x] Core dashboard components, filters and data export
- [x] GitHub repository updated with application code
- [ ] Final UI/UX review and refinements
- [ ] Performance and code-quality optimization
- [ ] Dashboard screenshots and final documentation
- [ ] Streamlit deployment and deployment verification

## Screenshots

### Executive Overview

![Delhi EV Charging Analytics — Executive Overview](streamlit_app/assets/screenshots/executive-overview.png)

## Disclaimer

This is an independent learning and portfolio project. It is not an official government or charging-network report. Findings and recommendations must be interpreted within the scope, quality and limitations of the available dataset.
