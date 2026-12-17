import sys
from pathlib import Path
from importlib import import_module

import streamlit as st

# ==========================================
# PROJECT PATH CONFIGURATION
# ==========================================

APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = APP_DIR.parent

for import_path in (APP_DIR, PROJECT_ROOT):
    if str(import_path) not in sys.path:
        sys.path.insert(0, str(import_path))


# ==========================================
# IMPORTS
# ==========================================

from config import APP_NAME, APP_TAGLINE, PAGE_CONFIG

from database.db_connection import (
    get_db_connection,
    fetch_data
)

from components.kpi_cards import render_kpi_cards

from components.charts import (
    render_operator_chart,
    render_district_chart,
    render_ac_dc_chart,
    render_power_chart,
    render_business_insights,
    render_download_button,
    render_data_coverage
)

from components.sidebar import render_filters


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(**PAGE_CONFIG)


# ==========================================
# PAGE MODULE IMPORTS
# ==========================================

try:
    render_operator_analysis = (
        import_module("pages.opearator_analysis").render
    )
except (ModuleNotFoundError, AttributeError) as error:
    st.error(f"Operator Analysis import error: {error}")
    render_operator_analysis = None


try:
    render_district_analysis = (
        import_module("pages.district_analysis").render
    )
except (ModuleNotFoundError, AttributeError) as error:
    st.error(f"District Analysis import error: {error}")
    render_district_analysis = None


try:
    render_power_analysis = (
        import_module("pages.power_analysis").render
    )
except (ModuleNotFoundError, AttributeError) as error:
    st.error(f"Power Analysis import error: {error}")
    render_power_analysis = None


try:
    render_connector_analysis = (
        import_module("pages.connector_analysis").render
    )
except (ModuleNotFoundError, AttributeError) as error:
    st.error(f"Connector Analysis import error: {error}")
    render_connector_analysis = None


try:
    render_access_pricing_analysis = (
        import_module("pages.access_pricing_analysis").render
    )
except (ModuleNotFoundError, AttributeError) as error:
    st.error(f"Access & Pricing import error: {error}")
    render_access_pricing_analysis = None


try:
    render_network_analysis = (
        import_module("pages.network_analysis").render
    )
except (ModuleNotFoundError, AttributeError) as error:
    st.error(f"Network Analysis import error: {error}")
    render_network_analysis = None


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1220;
    color: #F8FAFC;
}

#MainMenu,
footer,
header {
    visibility: hidden;
}

.block-container {
    padding-top: 1.6rem;
    padding-bottom: 2.5rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background-color: #111C2E;
    border-right: 1px solid #263449;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC;
}

.dashboard-title {
    font-size: 32px;
    font-weight: 750;
    color: #F8FAFC;
    margin-bottom: 5px;
    letter-spacing: -0.6px;
}

.dashboard-subtitle {
    font-size: 14px;
    color: #94A3B8;
    margin-bottom: 30px;
}

.hero-card {
    background: linear-gradient(135deg, #172337, #111C2E);
    border: 1px solid #263449;
    border-radius: 16px;
    padding: 24px 26px;
    margin: 8px 0 14px 0;
}

.hero-title {
    color: #34D399;
    font-size: 25px;
    font-weight: 750;
    margin: 0 0 9px 0;
}

.hero-description {
    color: #A8B5C7;
    font-size: 14px;
    line-height: 1.65;
    margin: 0;
}

.section-heading {
    color: #F8FAFC;
    font-size: 19px;
    font-weight: 700;
    margin-top: 22px;
    margin-bottom: 13px;
}

.kpi-card {
    background: linear-gradient(135deg, #172337, #111C2E);
    border: 1px solid #263449;
    border-radius: 16px;
    padding: 22px;
    min-height: 135px;
    transition: 0.3s ease;
}

.kpi-card:hover {
    border-color: #34D399;
    transform: translateY(-3px);
}

.kpi-icon {
    font-size: 25px;
    margin-bottom: 12px;
}

.kpi-label {
    color: #94A3B8;
    font-size: 13px;
    font-weight: 600;
}

.kpi-value {
    color: #F8FAFC;
    font-size: 29px;
    font-weight: 700;
    margin-top: 7px;
}

.kpi-description {
    color: #94A3B8;
    font-size: 12px;
    margin-top: 5px;
}

.stButton > button {
    background-color: #34D399;
    color: #0B1220;
    border: none;
    border-radius: 8px;
    font-weight: 650;
}

.stButton > button:hover {
    background-color: #6EE7B7;
    color: #0B1220;
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("## ⚡ EV INTELLIGENCE")
    st.caption("INFRASTRUCTURE ANALYTICS")

    st.divider()

    selected_page = st.radio(
        "NAVIGATION",
        [
            "Executive Overview",
            "Operator Analysis",
            "District Analysis",
            "Power Analysis",
            "Connector Analysis",
            "Access & Pricing",
            "Network Analysis"
        ],
        index=0
    )

    st.divider()

    st.caption("PROJECT INFORMATION")
    st.markdown("**Delhi EV Charging Network**")
    st.caption("Data coverage: Delhi core")
    st.caption("Records: 1,060")

    st.divider()

    st.markdown("### DATABASE STATUS")

    if st.button("Test MySQL Connection"):

        connection = get_db_connection()

        if connection:
            st.success("MySQL Connected Successfully!")
            connection.close()
        else:
            st.error("Connection Failed")


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown(
    f'<div class="dashboard-title">⚡ {APP_NAME}</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="dashboard-subtitle">{APP_TAGLINE}</div>',
    unsafe_allow_html=True
)


# ==========================================
# EXECUTIVE OVERVIEW
# ==========================================

if selected_page == "Executive Overview":

    st.markdown("### Executive Overview")

    st.caption(
        "A high-level view of Delhi's EV charging infrastructure."
    )

    st.markdown(
        '<div class="section-heading">Infrastructure Snapshot</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero-card">
        <h3 class="hero-title">Delhi EV Infrastructure Overview</h3>
        <p class="hero-description">
            Explore Delhi's EV charging infrastructure through
            operator distribution, district coverage, charging
            point composition and power capacity analysis.
            Use interactive filters to investigate the dataset.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "Note: These records represent infrastructure listings, "
        "not actual charging sessions or energy consumption."
    )

    # --------------------------------------
    # DASHBOARD FILTERS
    # --------------------------------------

    filter_data = fetch_data("""
        SELECT DISTINCT district, operator, network
        FROM vw_delhi_core
    """)

    if filter_data is None:
        st.error("Unable to load filter options.")
        st.stop()

    (
        selected_districts,
        selected_operators,
        selected_networks
    ) = render_filters(filter_data)

    # --------------------------------------
    # SQL FILTER CONDITIONS
    # --------------------------------------

    filter_conditions = []
    filter_params = []

    if selected_districts:

        placeholders = ", ".join(
            ["%s"] * len(selected_districts)
        )

        filter_conditions.append(
            f"district IN ({placeholders})"
        )

        filter_params.extend(selected_districts)

    if selected_operators:

        placeholders = ", ".join(
            ["%s"] * len(selected_operators)
        )

        filter_conditions.append(
            f"operator IN ({placeholders})"
        )

        filter_params.extend(selected_operators)

    if selected_networks:

        placeholders = ", ".join(
            ["%s"] * len(selected_networks)
        )

        filter_conditions.append(
            f"network IN ({placeholders})"
        )

        filter_params.extend(selected_networks)

    where_clause = (
        "WHERE " + " AND ".join(filter_conditions)
        if filter_conditions
        else ""
    )

    params = tuple(filter_params)

    # --------------------------------------
    # KPI CARDS
    # --------------------------------------

    kpi_data = fetch_data(f"""
        SELECT
            COUNT(*) AS total_stations,
            COUNT(DISTINCT BINARY operator) AS total_operators,
            COUNT(DISTINCT district) AS total_districts,
            COUNT(DISTINCT network) AS total_networks

        FROM vw_delhi_core
        {where_clause}
    """, params)

    if kpi_data is not None and len(kpi_data) > 0:
        render_kpi_cards(kpi_data[0])
    else:
        st.error("Unable to load KPI data.")

    # --------------------------------------
    # OPERATOR CHART
    # --------------------------------------

    operator_data = fetch_data(f"""
        SELECT
            operator,
            COUNT(*) AS total_stations

        FROM vw_delhi_core

        {where_clause}
        {"AND" if where_clause else "WHERE"}
        operator IS NOT NULL

        GROUP BY BINARY operator, operator

        ORDER BY total_stations DESC

        LIMIT 10
    """, params)

    st.divider()

    if operator_data is not None:
        render_operator_chart(operator_data)
    else:
        st.error("Unable to load operator data.")

    # --------------------------------------
    # DISTRICT CHART
    # --------------------------------------

    district_data = fetch_data(f"""
        SELECT
            district,
            COUNT(*) AS total_stations

        FROM vw_delhi_core

        {where_clause}
        {"AND" if where_clause else "WHERE"}
        district IS NOT NULL

        GROUP BY district

        ORDER BY total_stations DESC
    """, params)

    if district_data is not None:
        render_district_chart(district_data)
    else:
        st.error("Unable to load district data.")

    # --------------------------------------
    # AC VS DC CHART
    # --------------------------------------

    ac_dc_data = fetch_data(f"""
        SELECT
            'AC' AS charging_type,
            SUM(ac_points) AS charging_points

        FROM vw_delhi_core
        {where_clause}

        UNION ALL

        SELECT
            'DC' AS charging_type,
            SUM(dc_points) AS charging_points

        FROM vw_delhi_core
        {where_clause}
    """, params + params)

    if ac_dc_data is not None:
        render_ac_dc_chart(ac_dc_data)
    else:
        st.error("Unable to load AC/DC data.")

    # --------------------------------------
    # POWER CAPACITY CHART
    # --------------------------------------

    power_data = fetch_data(f"""
        SELECT
            CASE
                WHEN max_power_kw IS NULL
                    THEN 'Unknown'
                WHEN max_power_kw < 7
                    THEN 'Below 7 kW'
                WHEN max_power_kw < 22
                    THEN '7–21.99 kW'
                WHEN max_power_kw < 50
                    THEN '22–49.99 kW'
                WHEN max_power_kw < 80
                    THEN '50–79.99 kW'
                ELSE '80+ kW'
            END AS power_category,

            COUNT(*) AS total_stations

        FROM vw_delhi_core

        {where_clause}

        GROUP BY power_category

        ORDER BY MIN(
            COALESCE(max_power_kw, -1)
        )
    """, params)

    if power_data is not None:
        render_power_chart(power_data)
    else:
        st.error("Unable to load power capacity data.")

    # --------------------------------------
    # DATA COVERAGE
    # --------------------------------------

    coverage_data = fetch_data(f"""
        SELECT
            SUM(
                CASE
                    WHEN max_power_kw IS NOT NULL
                    THEN 1 ELSE 0
                END
            ) AS known_power,

            SUM(
                CASE
                    WHEN ac_points IS NOT NULL
                    THEN 1 ELSE 0
                END
            ) AS ac_records,

            SUM(
                CASE
                    WHEN dc_points IS NOT NULL
                    THEN 1 ELSE 0
                END
            ) AS dc_records

        FROM vw_delhi_core

        {where_clause}
    """, params)

    if coverage_data is not None:
        render_data_coverage(coverage_data)

    # --------------------------------------
    # BUSINESS INSIGHTS
    # --------------------------------------

    if kpi_data and operator_data and district_data:

        render_business_insights(
            kpi_data[0],
            operator_data,
            district_data
        )

    # --------------------------------------
    # EXPORT DATA
    # --------------------------------------

    export_data = fetch_data(f"""
        SELECT *
        FROM vw_delhi_core

        {where_clause}

        ORDER BY district, operator
    """, params)

    if export_data is not None:

        st.divider()
        st.subheader("Export Dashboard Data")

        render_download_button(export_data)


# ==========================================
# OPERATOR ANALYSIS
# ==========================================

elif selected_page == "Operator Analysis":

    if render_operator_analysis is None:
        st.error(
            "Operator Analysis page module could not be loaded."
        )
    else:
        render_operator_analysis()


# ==========================================
# DISTRICT ANALYSIS
# ==========================================

elif selected_page == "District Analysis":

    if render_district_analysis is None:
        st.error(
            "District Analysis page module could not be loaded."
        )
    else:
        render_district_analysis()


# ==========================================
# POWER ANALYSIS
# ==========================================

elif selected_page == "Power Analysis":

    if render_power_analysis is None:
        st.error(
            "Power Analysis page module could not be loaded."
        )
    else:
        render_power_analysis()


# ==========================================
# CONNECTOR ANALYSIS
# ==========================================

elif selected_page == "Connector Analysis":

    if render_connector_analysis is None:
        st.error(
            "Connector Analysis page module could not be loaded."
        )
    else:
        render_connector_analysis()


# ==========================================
# ACCESS & PRICING ANALYSIS
# ==========================================

elif selected_page == "Access & Pricing":

    if render_access_pricing_analysis is None:
        st.error(
            "Access & Pricing page module could not be loaded."
        )
    else:
        render_access_pricing_analysis()


# ==========================================
# NETWORK ANALYSIS
# ==========================================

elif selected_page == "Network Analysis":

    if render_network_analysis is None:
        st.error(
            "Network Analysis page module could not be loaded."
        )
    else:
        render_network_analysis()


# ==========================================
# OTHER DASHBOARD PAGES
# ==========================================

else:

    st.markdown(f"### {selected_page}")

    st.info(
        f"{selected_page} dashboard will be implemented "
        "in its dedicated module."
    )
