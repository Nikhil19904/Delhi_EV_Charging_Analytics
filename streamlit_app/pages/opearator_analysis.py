
import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_connection import fetch_data

from config import COLORS, CHART_CONFIG


# ==========================================
# OPERATOR ANALYSIS DASHBOARD
# ==========================================

def render():

    st.title("🏢 Operator Analysis")

    st.caption(
        "EV Charging Operator Intelligence Dashboard"
    )

    st.divider()

    # ======================================
    # TOP CONTROLS
    # ======================================

    control_col1, control_col2 = st.columns([2, 1])

    with control_col1:
        st.markdown("### Operator Performance Overview")

    with control_col2:
        top_n = st.selectbox(
            "Show Operators",
            [10, 20, 57],
            index=0
        )

    # ======================================
    # FETCH OPERATOR DATA
    # ======================================

    query = """
        SELECT
            operator,
            COUNT(*) AS total_listings,
            ROUND(AVG(max_power_kw), 2) AS avg_power_kw,
            SUM(ac_points) AS total_ac_points,
            SUM(dc_points) AS total_dc_points

        FROM vw_delhi_core

        WHERE operator IS NOT NULL
          AND TRIM(operator) != ''

        GROUP BY BINARY operator, operator

        ORDER BY total_listings DESC
    """

    operator_data = fetch_data(query)

    if operator_data is None:

        st.error(
            "Unable to fetch operator data from MySQL."
        )

        return

    if len(operator_data) == 0:

        st.warning("No operator records found.")

        return

    df = pd.DataFrame(operator_data)

    # ======================================
    # DATA PREPARATION
    # ======================================

    numeric_columns = [
        "total_listings",
        "avg_power_kw",
        "total_ac_points",
        "total_dc_points"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # ======================================
    # OPERATOR KPI METRICS
    # ======================================

    total_operators = df["operator"].nunique()

    total_listings = df["total_listings"].sum()

    total_ac = df["total_ac_points"].sum()

    total_dc = df["total_dc_points"].sum()

    st.markdown("### Infrastructure KPIs")

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("TOTAL OPERATORS", total_operators, "🏢"),
        ("TOTAL LISTINGS", total_listings, "⚡"),
        ("AC POINTS", total_ac, "🔌"),
        ("DC POINTS", total_dc, "🚀")
    ]

    for col, (label, value, icon) in zip(
        [col1, col2, col3, col4],
        metrics
    ):

        with col:

            st.markdown(f"""
                <div class="kpi-card">
                    <div class="kpi-icon">{icon}</div>
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value">{value:,.0f}</div>
                </div>
            """, unsafe_allow_html=True)

    st.divider()

    # ======================================
    # TOP OPERATORS CHART
    # ======================================

    st.subheader(
        f"Top {top_n} EV Charging Operators"
    )

    chart_df = df.head(top_n).copy()

    fig = px.bar(
        chart_df,
        x="operator",
        y="total_listings",
        color="total_listings",
        color_continuous_scale=[
            "#38BDF8",
            "#34D399"
        ],
        labels={
            "operator": "Operator",
            "total_listings": "Station Listings"
        },
        text="total_listings"
    )

    fig.update_traces(
        textposition="outside",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Station Listings: %{y}<extra></extra>"
        )
    )

    fig.update_layout(
        template="plotly_dark",
        height=480,
        showlegend=False,
        coloraxis_showscale=False,
        xaxis_title="Operator",
        yaxis_title="Station Listings",
        margin=dict(l=20, r=20, t=30, b=100)
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config=CHART_CONFIG
    )

    st.divider()

    # ======================================
    # POWER CAPACITY ANALYSIS
    # ======================================

    st.subheader("Power Capacity by Operator")

    power_df = df.dropna(
        subset=["avg_power_kw"]
    ).copy()

    if not power_df.empty:

        power_df = power_df.sort_values(
            "avg_power_kw",
            ascending=False
        ).head(top_n)

        power_fig = px.bar(
            power_df,
            x="operator",
            y="avg_power_kw",
            color="avg_power_kw",
            color_continuous_scale=[
                "#38BDF8",
                "#34D399"
            ],
            labels={
                "operator": "Operator",
                "avg_power_kw": "Average Power (kW)"
            }
        )

        power_fig.update_layout(
            template="plotly_dark",
            height=430,
            coloraxis_showscale=False,
            xaxis_title="Operator",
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

    st.divider()

    # ======================================
    # AC VS DC BY OPERATOR
    # ======================================

    st.subheader("AC vs DC Points by Operator")

    charging_df = df.head(top_n).copy()

    charging_df = charging_df[
        ["operator", "total_ac_points", "total_dc_points"]
    ]

    charging_long = charging_df.melt(
        id_vars="operator",
        value_vars=[
            "total_ac_points",
            "total_dc_points"
        ],
        var_name="charging_type",
        value_name="charging_points"
    )

    charging_long["charging_type"] = (
        charging_long["charging_type"]
        .map({
            "total_ac_points": "AC",
            "total_dc_points": "DC"
        })
    )

    charging_fig = px.bar(
        charging_long,
        x="operator",
        y="charging_points",
        color="charging_type",
        barmode="group",
        color_discrete_map={
            "AC": "#38BDF8",
            "DC": "#34D399"
        },
        labels={
            "operator": "Operator",
            "charging_points": "Charging Points",
            "charging_type": "Charging Type"
        }
    )

    charging_fig.update_layout(
        template="plotly_dark",
        height=450,
        xaxis_title="Operator",
        yaxis_title="Charging Points",
        margin=dict(l=20, r=20, t=30, b=100)
    )

    st.plotly_chart(
        charging_fig,
        use_container_width=True,
        config=CHART_CONFIG
    )

    st.divider()

    # ======================================
    # OPERATOR RANKING TABLE
    # ======================================

    st.subheader("Operator Ranking")

    ranking_df = df.copy()

    ranking_df.insert(
        0,
        "Rank",
        range(1, len(ranking_df) + 1)
    )

    ranking_df = ranking_df.rename(
        columns={
            "operator": "Operator",
            "total_listings": "Total Listings",
            "avg_power_kw": "Average Power (kW)",
            "total_ac_points": "AC Points",
            "total_dc_points": "DC Points"
        }
    )

    st.dataframe(
        ranking_df,
        use_container_width=True,
        hide_index=True
    )

    # ======================================
    # BUSINESS INSIGHTS
    # ======================================

    st.divider()

    st.subheader("📊 Key Business Insights")

    leading_operator = df.iloc[0]

    insight_col1, insight_col2 = st.columns(2)

    with insight_col1:

        st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-label">
                    Leading Operator by Listings
                </div>
                <div class="kpi-value">
                    {leading_operator['operator']}
                </div>
                <div class="kpi-description">
                    {leading_operator['total_listings']:,.0f}
                    station listings
                </div>
            </div>
        """, unsafe_allow_html=True)

    with insight_col2:

        known_power_df = df.dropna(
            subset=["avg_power_kw"]
        )

        if not known_power_df.empty:

            highest_power_operator = known_power_df.loc[
                known_power_df["avg_power_kw"].idxmax()
            ]

            st.markdown(f"""
                <div class="kpi-card">
                    <div class="kpi-label">
                        Highest Average Listed Power
                    </div>
                    <div class="kpi-value">
                        {highest_power_operator['operator']}
                    </div>
                    <div class="kpi-description">
                        {highest_power_operator['avg_power_kw']:.2f} kW
                        average listed power
                    </div>
                </div>
            """, unsafe_allow_html=True)

        else:

            st.info("No known power data for comparison.")

    st.caption(
        "Note: These are infrastructure listing counts, "
        "not market share, actual charging usage, "
        "or energy consumption. Missing values indicate "
        "unavailable listing information."
    )

    # ======================================
    # DOWNLOAD OPERATOR DATA
    # ======================================

    st.divider()

    st.subheader("Export Operator Analysis")

    csv_data = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇ Download Operator Data CSV",
        data=csv_data,
        file_name="delhi_ev_operator_analysis.csv",
        mime="text/csv"
    )
