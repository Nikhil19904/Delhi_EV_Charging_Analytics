
import pandas as pd
import plotly.express as px
import streamlit as st


def render_operator_chart(data):

    df = pd.DataFrame(data)

    if df.empty:
        st.info("No operator data available.")
        return

    fig = px.bar(
        df,
        x="operator",
        y="total_stations",
        title="Top 10 EV Charging Operators",
        color="total_stations",
        color_continuous_scale=["#38BDF8", "#34D399"],
        labels={
            "operator": "Operator",
            "total_stations": "Station Listings"
        }
    )

    fig.update_layout(
        template="plotly_dark",
        height=420,
        showlegend=False,
        coloraxis_showscale=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=60, b=20),
        xaxis_tickangle=-35
    )

    st.plotly_chart(fig, use_container_width=True)
    
    
def render_district_chart(data):

    df = pd.DataFrame(data)

    if df.empty:
        st.info("No district data available.")
        return

    fig = px.bar(
        df,
        x="district",
        y="total_stations",
        title="EV Charging Station Listings by District",
        color="total_stations",
        color_continuous_scale=["#38BDF8", "#34D399"],
        labels={
            "district": "District",
            "total_stations": "Station Listings"
        }
    )

    fig.update_layout(
        template="plotly_dark",
        height=420,
        showlegend=False,
        coloraxis_showscale=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=60, b=20),
        xaxis_tickangle=-35
    )

    st.plotly_chart(fig, use_container_width=True)



def render_ac_dc_chart(data):

    df = pd.DataFrame(data)

    if df.empty:
        st.info("No AC/DC data available.")
        return

    fig = px.pie(
        df,
        names="charging_type",
        values="charging_points",
        title="AC vs DC Charging Points",
        hole=0.65,
        color="charging_type",
        color_discrete_map={
            "AC": "#38BDF8",
            "DC": "#34D399"
        }
    )

    fig.update_traces(
        textposition="inside",
        textinfo="label+percent+value"
    )

    fig.update_layout(
        template="plotly_dark",
        height=420,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(fig, use_container_width=True)
    
    
def render_power_chart(data):

    df = pd.DataFrame(data)

    if df.empty:
        st.info("No power capacity data available.")
        return

    fig = px.bar(
        df,
        x="power_category",
        y="total_stations",
        title="EV Charging Infrastructure by Power Capacity",
        color="total_stations",
        color_continuous_scale=["#38BDF8", "#34D399"],
        labels={
            "power_category": "Power Category",
            "total_stations": "Station Listings"
        }
    )

    fig.update_layout(
        template="plotly_dark",
        height=420,
        showlegend=False,
        coloraxis_showscale=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=60, b=20),
        xaxis_tickangle=-25
    )

    st.plotly_chart(fig, use_container_width=True)
    

def render_business_insights(kpis, operator_data, district_data):

    st.subheader("📊 Key Business Insights")

    col1, col2 = st.columns(2)

    if operator_data:
        top_operator = operator_data[0]

        with col1:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-label">Leading Operator by Listings</div>
                    <div class="kpi-value">
                        {top_operator['operator']}
                    </div>
                    <p style="color:#94A3B8;">
                        {top_operator['total_stations']:,} station listings
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

    if district_data:
        top_district = district_data[0]

        with col2:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-label">District with Most Listings</div>
                    <div class="kpi-value">
                        {top_district['district']}
                    </div>
                    <p style="color:#94A3B8;">
                        {top_district['total_stations']:,} station listings
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.caption(
        "Insights describe listed charging infrastructure, "
        "not actual charging demand or utilization."
    )


def render_download_button(data):

    df = pd.DataFrame(data)

    if df.empty:
        st.info("No records available to download.")
        return

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Filtered Data (CSV)",
        data=csv_data,
        file_name="delhi_ev_filtered_data.csv",
        mime="text/csv",
        use_container_width=True
    )
    

def render_data_coverage(data):

    if not data:
        st.info("Data coverage information unavailable.")
        return

    coverage = data[0]

    st.subheader("Data Coverage & Quality")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Known Power Records",
            f"{coverage['known_power']:,}"
        )

    with col2:
        st.metric(
            "Records with AC Data",
            f"{coverage['ac_records']:,}"
        )

    with col3:
        st.metric(
            "Records with DC Data",
            f"{coverage['dc_records']:,}"
        )

    st.caption(
        "Missing information indicates unavailable listing data, "
        "not necessarily absence of charging infrastructure."
    )




