import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_connection import fetch_data
from config import CHART_CONFIG


def render():

    st.title("🌐 Network Analysis")
    st.caption(
        "Explore charging network distribution, infrastructure "
        "coverage and network-level comparisons across Delhi."
    )

    # ==========================================
    # LOAD DATA
    # ==========================================

    query = """
        SELECT
            name,
            operator,
            network,
            district,
            city,
            connectors,
            max_power_kw,
            ac_points,
            dc_points,
            n_points
        FROM vw_delhi_core
    """

    data = fetch_data(query)

    if data is None or len(data) == 0:
        st.warning("No network data available.")
        return

    df = pd.DataFrame(data)

    # ==========================================
    # DATA CLEANING
    # ==========================================

    text_columns = [
        "name", "operator", "network",
        "district", "city", "connectors"
    ]

    for col in text_columns:
        df[col] = (
            df[col]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
            .replace("", "Unknown")
        )

    numeric_columns = [
        "max_power_kw", "ac_points",
        "dc_points", "n_points"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        ).fillna(0)

    # Plotly layout properties and chart display options
    # must be passed separately.
    plot_template = CHART_CONFIG.get("template", "plotly_dark")
    plotly_config = {
        "displayModeBar": CHART_CONFIG.get("displayModeBar", False)
    }

    # ==========================================
    # SIDEBAR FILTERS
    # ==========================================

    st.sidebar.markdown("---")
    st.sidebar.subheader("🌐 Network Filters")

    networks = sorted(df["network"].unique())

    selected_networks = st.sidebar.multiselect(
        "Select Network",
        networks,
        default=networks,
        key="na_networks"
    )

    districts = sorted(df["district"].unique())

    selected_districts = st.sidebar.multiselect(
        "Select District",
        districts,
        default=districts,
        key="na_districts"
    )

    filtered_df = df[
        df["network"].isin(selected_networks)
        & df["district"].isin(selected_districts)
    ].copy()

    if filtered_df.empty:
        st.warning("No records match the selected filters.")
        return

    # ==========================================
    # KPI CARDS
    # ==========================================

    total_listings = len(filtered_df)
    total_networks = filtered_df["network"].nunique()
    total_operators = filtered_df["operator"].nunique()
    total_power = filtered_df["max_power_kw"].sum()
    total_points = filtered_df["n_points"].sum()

    k1, k2, k3, k4, k5 = st.columns(5)

    k1.metric("Total Listings", f"{total_listings:,}")
    k2.metric("Networks", f"{total_networks:,}")
    k3.metric("Operators", f"{total_operators:,}")
    k4.metric("Listed Power", f"{total_power:,.1f} kW")
    k5.metric("Charging Points", f"{total_points:,.0f}")

    st.markdown("---")

    # ==========================================
    # NETWORK DISTRIBUTION
    # ==========================================

    st.subheader("Network Distribution")

    network_counts = (
        filtered_df["network"]
        .value_counts()
        .reset_index()
    )

    network_counts.columns = ["Network", "Listings"]

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            network_counts.sort_values(
                "Listings", ascending=True
            ),
            x="Listings",
            y="Network",
            orientation="h",
            color="Listings",
            color_continuous_scale="Teal",
            title="Listings by Network"
        )

        fig.update_layout(template=plot_template)
        st.plotly_chart(
            fig,
            use_container_width=True,
            config=plotly_config
        )

    with col2:
        fig = px.pie(
            network_counts,
            names="Network",
            values="Listings",
            hole=0.55,
            title="Network Share"
        )

        fig.update_layout(template=plot_template)
        st.plotly_chart(
            fig,
            use_container_width=True,
            config=plotly_config
        )

    # ==========================================
    # OPERATOR COMPARISON
    # ==========================================

    st.markdown("---")
    st.subheader("Network-wise Operator Comparison")

    operator_network = (
        filtered_df.groupby(["network", "operator"])
        .size()
        .reset_index(name="Listings")
    )

    fig = px.bar(
        operator_network,
        x="network",
        y="Listings",
        color="operator",
        barmode="stack",
        title="Operator Contribution Across Networks"
    )

    fig.update_layout(template=plot_template)
    st.plotly_chart(
        fig,
        use_container_width=True,
        config=plotly_config
    )

    # ==========================================
    # DISTRICT COVERAGE
    # ==========================================

    st.markdown("---")
    st.subheader("District Coverage by Network")

    district_network = (
        filtered_df.groupby(["district", "network"])
        .size()
        .reset_index(name="Listings")
    )

    fig = px.bar(
        district_network,
        x="district",
        y="Listings",
        color="network",
        barmode="stack",
        title="Network Presence Across Districts"
    )

    fig.update_layout(template=plot_template)
    st.plotly_chart(
        fig,
        use_container_width=True,
        config=plotly_config
    )

    # ==========================================
    # POWER CAPACITY
    # ==========================================

    st.markdown("---")
    st.subheader("Network-wise Power Capacity")

    power_summary = (
        filtered_df.groupby("network")
        .agg(
            Total_Listed_Power_kW=("max_power_kw", "sum"),
            Average_Max_Power_kW=("max_power_kw", "mean"),
            Total_Charging_Points=("n_points", "sum"),
            Total_AC_Points=("ac_points", "sum"),
            Total_DC_Points=("dc_points", "sum")
        )
        .reset_index()
    )

    fig = px.bar(
        power_summary.sort_values(
            "Total_Listed_Power_kW",
            ascending=False
        ),
        x="network",
        y="Total_Listed_Power_kW",
        color="Total_Listed_Power_kW",
        color_continuous_scale="Teal",
        title="Total Listed Power by Network"
    )

    fig.update_layout(template=plot_template)
    st.plotly_chart(
        fig,
        use_container_width=True,
        config=plotly_config
    )

    # ==========================================
    # NETWORK SUMMARY TABLE
    # ==========================================

    st.markdown("---")
    st.subheader("Network Infrastructure Summary")

    summary = (
        filtered_df.groupby("network")
        .agg(
            Total_Listings=("name", "count"),
            Operators=("operator", "nunique"),
            Districts_Covered=("district", "nunique"),
            Cities_Covered=("city", "nunique"),
            Total_Power_kW=("max_power_kw", "sum"),
            Average_Power_kW=("max_power_kw", "mean"),
            Charging_Points=("n_points", "sum"),
            AC_Points=("ac_points", "sum"),
            DC_Points=("dc_points", "sum")
        )
        .reset_index()
        .sort_values("Total_Listings", ascending=False)
    )

    display_summary = summary.copy()

    for col in ["Total_Power_kW", "Average_Power_kW"]:
        display_summary[col] = display_summary[col].round(2)

    st.dataframe(
        display_summary,
        use_container_width=True,
        hide_index=True
    )

    # ==========================================
    # BUSINESS INSIGHTS
    # ==========================================

    st.markdown("---")
    st.subheader("💡 Network Insights")

    top_network = summary.iloc[0]

    top_power_network = power_summary.sort_values(
        "Total_Listed_Power_kW",
        ascending=False
    ).iloc[0]

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            f"**Highest Listing Coverage:** "
            f"{top_network['network']} has "
            f"{int(top_network['Total_Listings'])} "
            f"listed locations in the selected data."
        )

    with col2:
        st.info(
            f"**Highest Listed Power:** "
            f"{top_power_network['network']} has "
            f"{top_power_network['Total_Listed_Power_kW']:,.1f} "
            f"kW of summed maximum-power ratings."
        )

    st.caption(
        "Note: This dashboard analyses listed charging "
        "infrastructure. Summed power ratings do not represent "
        "actual electricity consumption, utilization or energy demand."
    )

    # ==========================================
    # DOWNLOAD REPORT
    # ==========================================

    st.markdown("---")
    st.subheader("📥 Download Network Report")

    csv = summary.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="Download Network Summary CSV",
        data=csv,
        file_name="delhi_ev_network_analysis.csv",
        mime="text/csv",
        key="na_download"
    )
