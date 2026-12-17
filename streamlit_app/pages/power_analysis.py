
import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_connection import fetch_data
from config import COLORS, CHART_CONFIG


def render():

    st.markdown("## ⚡ Power Analysis")
    st.caption(
        "Explore charging infrastructure power capacity "
        "across Delhi."
    )

    # ======================================
    # FETCH POWER DATA
    # ======================================

    query = """
        SELECT
            district,
            operator,
            network,
            max_power_kw,
            ac_points,
            dc_points
        FROM vw_delhi_core
    """

    data = fetch_data(query)

    if not data:
        st.warning("No power data available.")
        return

    df = pd.DataFrame(data)

    df["max_power_kw"] = pd.to_numeric(
        df["max_power_kw"], errors="coerce"
    )

    df["ac_points"] = pd.to_numeric(
        df["ac_points"], errors="coerce"
    )

    df["dc_points"] = pd.to_numeric(
        df["dc_points"], errors="coerce"
    )

    # ======================================
    # KPI CALCULATIONS
    # ======================================

    total_records = len(df)

    known_power = df["max_power_kw"].notna().sum()

    avg_power = df["max_power_kw"].mean()

    median_power = df["max_power_kw"].median()

    high_power = (
        df["max_power_kw"] >= 80
    ).sum()

    # ======================================
    # KPI CARDS
    # ======================================

    st.markdown("### Power Infrastructure Snapshot")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Listings",
            f"{total_records:,}"
        )

    with col2:
        st.metric(
            "Known Power Records",
            f"{known_power:,}"
        )

    with col3:
        st.metric(
            "Average Power",
            f"{avg_power:.2f} kW"
            if pd.notna(avg_power)
            else "N/A"
        )

    with col4:
        st.metric(
            "80+ kW Listings",
            f"{high_power:,}"
        )

    st.divider()

    # ======================================
    # POWER CATEGORY
    # ======================================

    st.markdown("### Power Capacity Distribution")

    def categorize_power(power):

        if pd.isna(power):
            return "Unknown"

        elif power < 7:
            return "Below 7 kW"

        elif power < 22:
            return "7–21.99 kW"

        elif power < 50:
            return "22–49.99 kW"

        elif power < 80:
            return "50–79.99 kW"

        else:
            return "80+ kW"

    df["power_category"] = df[
        "max_power_kw"
    ].apply(categorize_power)

    category_order = [
        "Below 7 kW",
        "7–21.99 kW",
        "22–49.99 kW",
        "50–79.99 kW",
        "80+ kW",
        "Unknown"
    ]

    category_data = (
        df["power_category"]
        .value_counts()
        .reindex(category_order, fill_value=0)
        .reset_index()
    )

    category_data.columns = [
        "Power Category",
        "Listings"
    ]

    fig_category = px.bar(
        category_data,
        x="Power Category",
        y="Listings",
        color="Power Category",
        text="Listings",
        template=CHART_CONFIG["template"],
        title="Listings by Power Capacity"
    )

    fig_category.update_layout(
        showlegend=False,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(
        fig_category,
        use_container_width=True
    )

    st.divider()

    # ======================================
    # POWER BY OPERATOR
    # ======================================

    st.markdown("### Operator-wise Power Analysis")

    operator_data = (
        df.dropna(subset=["max_power_kw", "operator"])
        .groupby("operator", as_index=False)
        .agg(
            Average_Power=("max_power_kw", "mean"),
            Maximum_Power=("max_power_kw", "max"),
            Total_Listings=("max_power_kw", "count")
        )
        .sort_values(
            "Average_Power",
            ascending=False
        )
        .head(15)
    )

    if not operator_data.empty:

        fig_operator = px.bar(
            operator_data,
            x="operator",
            y="Average_Power",
            color="Average_Power",
            text_auto=".1f",
            template=CHART_CONFIG["template"],
            title="Average Power by Operator"
        )

        fig_operator.update_layout(
            xaxis_title="Operator",
            yaxis_title="Average Power (kW)",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(
            fig_operator,
            use_container_width=True
        )

        st.dataframe(
            operator_data,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No operator power data available.")

    st.divider()

    # ======================================
    # DISTRICT-WISE POWER
    # ======================================

    st.markdown("### District-wise Power Analysis")

    district_data = (
        df.dropna(subset=["max_power_kw", "district"])
        .groupby("district", as_index=False)
        .agg(
            Average_Power=("max_power_kw", "mean"),
            Maximum_Power=("max_power_kw", "max"),
            Known_Power_Records=("max_power_kw", "count")
        )
        .sort_values(
            "Average_Power",
            ascending=False
        )
    )

    if not district_data.empty:

        fig_district = px.bar(
            district_data,
            x="district",
            y="Average_Power",
            color="Average_Power",
            text_auto=".1f",
            template=CHART_CONFIG["template"],
            title="Average Power by District"
        )

        fig_district.update_layout(
            xaxis_title="District",
            yaxis_title="Average Power (kW)",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(
            fig_district,
            use_container_width=True
        )

        st.dataframe(
            district_data,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No district power data available.")

    st.divider()

    # ======================================
    # POWER DISTRIBUTION
    # ======================================

    st.markdown("### Power Value Distribution")

    power_values = df.dropna(
        subset=["max_power_kw"]
    )

    if not power_values.empty:

        fig_histogram = px.histogram(
            power_values,
            x="max_power_kw",
            nbins=30,
            template=CHART_CONFIG["template"],
            title="Distribution of Maximum Power"
        )

        fig_histogram.update_layout(
            xaxis_title="Maximum Power (kW)",
            yaxis_title="Number of Listings",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(
            fig_histogram,
            use_container_width=True
        )

    st.divider()

    # ======================================
    # DATA COVERAGE
    # ======================================

    st.markdown("### Power Data Coverage")

    missing_power = df["max_power_kw"].isna().sum()

    coverage_percentage = (
        known_power / total_records * 100
        if total_records > 0
        else 0
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Power Data Available",
            f"{known_power:,}"
        )

    with col2:
        st.metric(
            "Power Data Missing",
            f"{missing_power:,}"
        )

    st.progress(
        coverage_percentage / 100
    )

    st.caption(
        f"{coverage_percentage:.2f}% of listings "
        "have a recorded maximum power value."
    )

    st.divider()

    # ======================================
    # BUSINESS INSIGHTS
    # ======================================

    st.markdown("### Business Insights")

    if pd.notna(avg_power):

        st.info(
            f"Average recorded maximum power is "
            f"{avg_power:.2f} kW."
        )

    if pd.notna(median_power):

        st.info(
            f"Median recorded maximum power is "
            f"{median_power:.2f} kW."
        )

    st.info(
        f"{high_power} listings have recorded "
        "maximum power of 80 kW or above."
    )

    st.warning(
        "These figures describe listed infrastructure "
        "capacity, not actual energy consumption, "
        "charging sessions, or station utilization."
    )

    # ======================================
    # EXPORT DATA
    # ======================================

    st.divider()

    st.markdown("### Export Power Analysis")

    csv_data = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Power Analysis CSV",
        data=csv_data,
        file_name="delhi_ev_power_analysis.csv",
        mime="text/csv"
    )
