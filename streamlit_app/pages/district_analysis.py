
import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_connection import fetch_data
from config import CHART_CONFIG


def render():

    st.title("📍 District Analysis")
    st.caption("District-wise EV Charging Infrastructure Intelligence")
    st.divider()

    # ---------------------------------
    # DATA FETCHING
    # ---------------------------------

    query = """
        SELECT
            district,
            COUNT(*) AS total_listings,
            COUNT(DISTINCT operator) AS total_operators,
            SUM(ac_points) AS total_ac_points,
            SUM(dc_points) AS total_dc_points,
            ROUND(AVG(max_power_kw), 2) AS avg_power_kw
        FROM vw_delhi_core
        WHERE district IS NOT NULL
          AND TRIM(district) != ''
        GROUP BY district
        ORDER BY total_listings DESC
    """

    district_data = fetch_data(query)

    if district_data is None:
        st.error("Unable to fetch district data from MySQL.")
        return

    if len(district_data) == 0:
        st.warning("No district records found.")
        return

    df = pd.DataFrame(district_data)

    numeric_columns = [
        "total_listings",
        "total_operators",
        "total_ac_points",
        "total_dc_points",
        "avg_power_kw"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # ---------------------------------
    # FILTER
    # ---------------------------------

    st.subheader("District Filters")

    selected_districts = st.multiselect(
        "Select Districts",
        options=df["district"].tolist(),
        default=df["district"].tolist()
    )

    if not selected_districts:
        st.info("Please select at least one district.")
        return

    filtered_df = df[df["district"].isin(selected_districts)].copy()

    # ---------------------------------
    # KPI CARDS
    # ---------------------------------

    st.divider()
    st.subheader("District Infrastructure KPIs")

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("DISTRICTS", len(filtered_df)),
        ("STATION LISTINGS", filtered_df["total_listings"].sum()),
        ("AC POINTS", filtered_df["total_ac_points"].sum()),
        ("DC POINTS", filtered_df["total_dc_points"].sum())
    ]

    for col, (label, value) in zip(
        [col1, col2, col3, col4], metrics
    ):
        with col:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value">{value:,.0f}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    # ---------------------------------
    # DISTRICT LISTINGS CHART
    # ---------------------------------

    st.divider()
    st.subheader("Station Listings by District")

    fig = px.bar(
        filtered_df.sort_values(
            "total_listings", ascending=True
        ),
        x="total_listings",
        y="district",
        orientation="h",
        color="total_listings",
        color_continuous_scale=["#38BDF8", "#34D399"],
        text="total_listings",
        labels={
            "district": "District",
            "total_listings": "Station Listings"
        }
    )

    fig.update_layout(
        template="plotly_dark",
        height=480,
        coloraxis_showscale=False,
        xaxis_title="Station Listings",
        yaxis_title="District",
        margin=dict(l=20, r=20, t=30, b=30)
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config=CHART_CONFIG
    )

    # ---------------------------------
    # AC VS DC CHART
    # ---------------------------------

    st.divider()
    st.subheader("AC vs DC Charging Points")

    charging_df = filtered_df[
        ["district", "total_ac_points", "total_dc_points"]
    ].melt(
        id_vars="district",
        var_name="charging_type",
        value_name="charging_points"
    )

    charging_df["charging_type"] = charging_df[
        "charging_type"
    ].map({
        "total_ac_points": "AC",
        "total_dc_points": "DC"
    })

    charging_fig = px.bar(
        charging_df,
        x="district",
        y="charging_points",
        color="charging_type",
        barmode="group",
        color_discrete_map={
            "AC": "#38BDF8",
            "DC": "#34D399"
        },
        labels={
            "district": "District",
            "charging_points": "Charging Points",
            "charging_type": "Charging Type"
        }
    )

    charging_fig.update_layout(
        template="plotly_dark",
        height=450,
        xaxis_title="District",
        yaxis_title="Charging Points",
        margin=dict(l=20, r=20, t=30, b=100)
    )

    st.plotly_chart(
        charging_fig,
        use_container_width=True,
        config=CHART_CONFIG
    )

    # ---------------------------------
    # POWER CAPACITY
    # ---------------------------------

    st.divider()
    st.subheader("Average Power Capacity by District")

    power_df = filtered_df.dropna(
        subset=["avg_power_kw"]
    ).sort_values(
        "avg_power_kw", ascending=False
    )

    if not power_df.empty:

        power_fig = px.bar(
            power_df,
            x="district",
            y="avg_power_kw",
            color="avg_power_kw",
            color_continuous_scale=["#38BDF8", "#34D399"],
            labels={
                "district": "District",
                "avg_power_kw": "Average Power (kW)"
            }
        )

        power_fig.update_layout(
            template="plotly_dark",
            height=430,
            coloraxis_showscale=False,
            xaxis_title="District",
            yaxis_title="Average Power (kW)",
            margin=dict(l=20, r=20, t=30, b=100)
        )

        st.plotly_chart(
            power_fig,
            use_container_width=True,
            config=CHART_CONFIG
        )

    else:
        st.info("No known power capacity data available.")

    # ---------------------------------
    # DISTRICT RANKING TABLE
    # ---------------------------------

    st.divider()
    st.subheader("District Performance Ranking")

    ranking_df = filtered_df.sort_values(
        "total_listings", ascending=False
    ).copy()

    ranking_df.insert(
        0, "Rank", range(1, len(ranking_df) + 1)
    )

    ranking_df = ranking_df.rename(columns={
        "district": "District",
        "total_listings": "Station Listings",
        "total_operators": "Unique Operators",
        "total_ac_points": "AC Points",
        "total_dc_points": "DC Points",
        "avg_power_kw": "Average Power (kW)"
    })

    st.dataframe(
        ranking_df,
        use_container_width=True,
        hide_index=True
    )

    # ---------------------------------
    # BUSINESS INSIGHTS
    # ---------------------------------

    st.divider()
    st.subheader("📊 Key District Insights")

    leading_district = filtered_df.loc[
        filtered_df["total_listings"].idxmax()
    ]

    insight_col1, insight_col2 = st.columns(2)

    with insight_col1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">
                    Leading District by Listings
                </div>
                <div class="kpi-value">
                    {leading_district['district']}
                </div>
                <div class="kpi-description">
                    {leading_district['total_listings']:,.0f}
                    station listings
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with insight_col2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">
                    Districts Selected
                </div>
                <div class="kpi-value">
                    {len(filtered_df)}
                </div>
                <div class="kpi-description">
                    Included in current analysis
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.caption(
        "Note: Station listings represent infrastructure records, "
        "not actual charging sessions or energy consumption. "
        "Missing power values indicate unavailable information."
    )

    # ---------------------------------
    # CSV EXPORT
    # ---------------------------------

    st.divider()
    st.subheader("Export District Analysis")

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇ Download District Analysis CSV",
        data=csv_data,
        file_name="delhi_ev_district_analysis.csv",
        mime="text/csv"
    )
