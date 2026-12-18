
import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_connection import fetch_data
from config import CHART_CONFIG


def render():

    st.markdown("## 🔌 Connector Analysis")
    st.caption(
        "Explore connector types, charging point availability "
        "and operator-wise connector infrastructure across Delhi."
    )

    # ======================================
    # FETCH CONNECTOR DATA
    # ======================================

    query = """
    SELECT
        operator,
        district,
        connectors,
        ac_points,
        dc_points
    FROM vw_delhi_core
"""

    data = fetch_data(query)

    if data is None or len(data) == 0:
        st.warning("No connector data available.")
        return

    df = pd.DataFrame(data)

    # ======================================
    # REQUIRED COLUMN CHECK
    # ======================================

    required_columns = [
        "operator",
        "district",
        "ac_points",
        "dc_points"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        st.error(
            f"Required columns missing: {missing_columns}"
        )
        return

    # ======================================
    # CONNECTOR COLUMN DETECTION
    # ======================================

    possible_columns = [
        "connector_types",
        "connector_type",
        "connectors",
        "connector_details",
        "connector"
    ]

    connector_column = next(
        (
            column for column in possible_columns
            if column in df.columns
        ),
        None
    )

    if connector_column is None:

        st.error(
            "Connector column was not found in "
            "vw_delhi_core."
        )

        st.info(
            "Please check the actual connector column "
            "name in your MySQL view."
        )

        return

    df[connector_column] = (
        df[connector_column]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
    )

    df["ac_points"] = pd.to_numeric(
        df["ac_points"],
        errors="coerce"
    )

    df["dc_points"] = pd.to_numeric(
        df["dc_points"],
        errors="coerce"
    )

    # ======================================
    # FILTERS
    # ======================================

    st.markdown("### Analysis Filters")

    col1, col2 = st.columns(2)

    with col1:

        operators = sorted(
            df["operator"].dropna().unique().tolist()
        )

        selected_operators = st.multiselect(
            "Select Operators",
            operators,
            default=operators
        )

    with col2:

        districts = sorted(
            df["district"].dropna().unique().tolist()
        )

        selected_districts = st.multiselect(
            "Select Districts",
            districts,
            default=districts
        )

    filtered_df = df[
        df["operator"].isin(selected_operators)
        & df["district"].isin(selected_districts)
    ].copy()

    if filtered_df.empty:
        st.warning("No records match the selected filters.")
        return

    # ======================================
    # CONNECTOR KPI CALCULATIONS
    # ======================================

    total_listings = len(filtered_df)

    unique_connectors = (
        filtered_df[connector_column]
        .nunique()
    )

    known_connector_records = (
        filtered_df[connector_column]
        .ne("Unknown")
        .sum()
    )

    total_ac_points = (
        filtered_df["ac_points"]
        .fillna(0)
        .sum()
    )

    total_dc_points = (
        filtered_df["dc_points"]
        .fillna(0)
        .sum()
    )

    # ======================================
    # KPI CARDS
    # ======================================

    st.divider()

    st.markdown("### Connector Infrastructure Snapshot")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Listings",
            f"{total_listings:,}"
        )

    with col2:
        st.metric(
            "Connector Categories",
            f"{unique_connectors:,}"
        )

    with col3:
        st.metric(
            "AC Charging Points",
            f"{total_ac_points:,.0f}"
        )

    with col4:
        st.metric(
            "DC Charging Points",
            f"{total_dc_points:,.0f}"
        )

    st.divider()

    # ======================================
    # CONNECTOR DISTRIBUTION
    # ======================================

    st.markdown("### Connector Type Distribution")

    connector_data = (
        filtered_df[connector_column]
        .value_counts()
        .reset_index()
    )

    connector_data.columns = [
        "Connector Type",
        "Listings"
    ]

    fig_connector = px.bar(
        connector_data.head(15),
        x="Listings",
        y="Connector Type",
        orientation="h",
        text="Listings",
        color="Listings",
        template=CHART_CONFIG["template"],
        title="Top 15 Connector Types by Listing Count"
    )

    fig_connector.update_layout(
        yaxis={"categoryorder": "total ascending"},
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        showlegend=False
    )

    st.plotly_chart(
        fig_connector,
        use_container_width=True
    )

    # ======================================
    # CONNECTOR SHARE
    # ======================================

    st.markdown("### Connector Category Share")

    fig_share = px.pie(
        connector_data.head(10),
        names="Connector Type",
        values="Listings",
        hole=0.55,
        template=CHART_CONFIG["template"],
        title="Top Connector Categories"
    )

    fig_share.update_layout(
        paper_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(
        fig_share,
        use_container_width=True
    )

    st.divider()

    # ======================================
    # AC VS DC COMPARISON
    # ======================================

    st.markdown("### AC vs DC Charging Points")

    ac_dc_data = pd.DataFrame({
        "Charging Type": ["AC", "DC"],
        "Charging Points": [
            total_ac_points,
            total_dc_points
        ]
    })

    fig_acdc = px.bar(
        ac_dc_data,
        x="Charging Type",
        y="Charging Points",
        color="Charging Type",
        text="Charging Points",
        template=CHART_CONFIG["template"],
        title="AC and DC Charging Point Comparison"
    )

    fig_acdc.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        showlegend=False
    )

    st.plotly_chart(
        fig_acdc,
        use_container_width=True
    )

    st.divider()

    # ======================================
    # OPERATOR-WISE CONNECTOR ANALYSIS
    # ======================================

    st.markdown("### Operator-wise Connector Availability")

    operator_connector = (
        filtered_df.groupby(
            ["operator", connector_column],
            dropna=False
        )
        .size()
        .reset_index(name="Listings")
    )

    operator_summary = (
        operator_connector
        .groupby("operator")["Listings"]
        .sum()
        .sort_values(ascending=False)
        .head(15)
        .index
    )

    operator_chart_data = operator_connector[
        operator_connector["operator"].isin(
            operator_summary
        )
    ]

    fig_operator = px.bar(
        operator_chart_data,
        x="operator",
        y="Listings",
        color=connector_column,
        barmode="stack",
        template=CHART_CONFIG["template"],
        title="Connector Distribution Across Top Operators"
    )

    fig_operator.update_layout(
        xaxis_title="Operator",
        yaxis_title="Number of Listings",
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(
        fig_operator,
        use_container_width=True
    )

    st.divider()

    # ======================================
    # DISTRICT-WISE CONNECTOR ANALYSIS
    # ======================================

    st.markdown("### District-wise Connector Distribution")

    district_connector = (
        filtered_df.groupby(
            ["district", connector_column],
            dropna=False
        )
        .size()
        .reset_index(name="Listings")
    )

    fig_district = px.bar(
        district_connector,
        x="district",
        y="Listings",
        color=connector_column,
        barmode="stack",
        template=CHART_CONFIG["template"],
        title="Connector Distribution by District"
    )

    fig_district.update_layout(
        xaxis_title="District",
        yaxis_title="Number of Listings",
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(
        fig_district,
        use_container_width=True
    )

    st.divider()

    # ======================================
    # CONNECTOR DATA TABLE
    # ======================================

    st.markdown("### Connector Summary Table")

    st.dataframe(
        connector_data,
        use_container_width=True,
        hide_index=True
    )

    # ======================================
    # BUSINESS INSIGHTS
    # ======================================

    st.markdown("### Business Insights")

    st.info(
        f"The filtered dataset contains "
        f"{unique_connectors} distinct connector categories."
    )

    st.info(
        f"{known_connector_records:,} listings contain "
        "a recorded connector value other than Unknown."
    )

    if total_ac_points + total_dc_points > 0:

        ac_percentage = (
            total_ac_points
            / (total_ac_points + total_dc_points)
        ) * 100

        dc_percentage = 100 - ac_percentage

        st.info(
            f"AC points account for {ac_percentage:.2f}% "
            f"and DC points account for {dc_percentage:.2f}% "
            "of the recorded AC/DC point total."
        )

    st.warning(
        "Connector categories describe listed infrastructure. "
        "They do not indicate actual charging activity, "
        "utilization, or energy consumption."
    )

    # ======================================
    # EXPORT DATA
    # ======================================

    st.divider()

    st.markdown("### Export Connector Analysis")

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Connector Analysis CSV",
        data=csv_data,
        file_name="delhi_ev_connector_analysis.csv",
        mime="text/csv"
    )
