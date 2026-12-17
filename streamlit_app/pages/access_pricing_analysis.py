
import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_connection import fetch_data
from config import CHART_CONFIG


# ==========================================
# PAGE CONFIGURATION
# ==========================================

def render():

    st.markdown("## Access & Pricing Analysis")

    st.caption(
        "Explore charging station access types, pricing categories "
        "and pricing transparency across Delhi."
    )

    st.divider()

    # ======================================
    # LOAD DATA
    # ======================================

    data = fetch_data("""
        SELECT
            name,
            operator,
            network,
            district,
            access,
            pricing,
            pricing_category
        FROM vw_delhi_core
    """)

    if data is None:
        st.error("Unable to load Access & Pricing data.")
        return

    if len(data) == 0:
        st.warning("No records available.")
        return

    df = pd.DataFrame(data)

    # ======================================
    # DATA CLEANING
    # ======================================

    for column in [
        "access",
        "pricing",
        "pricing_category",
        "operator",
        "district",
        "network"
    ]:
        df[column] = (
            df[column]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
            .replace("", "Unknown")
        )

    df["access_display"] = df["access"].replace(
        {"Unknown": "Unknown"}
    )

    df["pricing_display"] = df["pricing_category"].replace(
        {"Unknown": "Unknown"}
    )

    # ======================================
    # SIDEBAR FILTERS
    # ======================================

    st.sidebar.markdown("## Access & Pricing Filters")

    operators = sorted(
        df["operator"].unique().tolist()
    )

    districts = sorted(
        df["district"].unique().tolist()
    )

    selected_operators = st.sidebar.multiselect(
        "Select Operators",
        operators,
        default=operators,
        key="ap_operators"
    )

    selected_districts = st.sidebar.multiselect(
        "Select Districts",
        districts,
        default=districts,
        key="ap_districts"
    )

    filtered_df = df[
        df["operator"].isin(selected_operators)
        & df["district"].isin(selected_districts)
    ].copy()

    if filtered_df.empty:
        st.warning("No data available for selected filters.")
        return

    # ======================================
    # KPI CARDS
    # ======================================

    total_listings = len(filtered_df)

    public_listings = filtered_df["access"].isin([
        "Public",
        "Public - Membership Required",
        "Public - Pay At Location"
    ]).sum()

    paid_listings = (
        filtered_df["pricing_category"] == "Paid"
    ).sum()

    free_listings = (
        filtered_df["pricing_category"] == "Free"
    ).sum()

    unknown_pricing = (
        filtered_df["pricing_category"] == "Unknown"
    ).sum()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Listings",
            f"{total_listings:,}"
        )

    with col2:
        st.metric(
            "Public Access",
            f"{public_listings:,}"
        )

    with col3:
        st.metric(
            "Paid Listings",
            f"{paid_listings:,}"
        )

    with col4:
        st.metric(
            "Free Listings",
            f"{free_listings:,}"
        )

    st.divider()

    # ======================================
    # ACCESS DISTRIBUTION
    # ======================================

    st.markdown("### Access Type Distribution")

    access_data = (
        filtered_df["access"]
        .value_counts()
        .reset_index()
    )

    access_data.columns = [
        "Access Type",
        "Total Listings"
    ]

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            access_data,
            x="Total Listings",
            y="Access Type",
            orientation="h",
            color="Total Listings",
            title="Listings by Access Type",
            template=CHART_CONFIG["template"]
        )

        fig.update_layout(
            showlegend=False,
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig = px.pie(
            access_data,
            names="Access Type",
            values="Total Listings",
            hole=0.55,
            title="Access Composition",
            template=CHART_CONFIG["template"]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    # ======================================
    # PRICING DISTRIBUTION
    # ======================================

    st.markdown("### Pricing Category Analysis")

    pricing_data = (
        filtered_df["pricing_category"]
        .value_counts()
        .reset_index()
    )

    pricing_data.columns = [
        "Pricing Category",
        "Total Listings"
    ]

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            pricing_data,
            x="Pricing Category",
            y="Total Listings",
            color="Pricing Category",
            title="Pricing Category Distribution",
            template=CHART_CONFIG["template"]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig = px.pie(
            pricing_data,
            names="Pricing Category",
            values="Total Listings",
            hole=0.55,
            title="Pricing Transparency",
            template=CHART_CONFIG["template"]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    # ======================================
    # OPERATOR-WISE PRICING
    # ======================================

    st.markdown("### Operator-wise Pricing Analysis")

    operator_data = (
        filtered_df.groupby(
            ["operator", "pricing_category"],
            dropna=False
        )
        .size()
        .reset_index(name="Total Listings")
    )

    fig = px.bar(
        operator_data,
        x="operator",
        y="Total Listings",
        color="pricing_category",
        barmode="stack",
        title="Pricing Categories by Operator",
        template=CHART_CONFIG["template"]
    )

    fig.update_layout(
        xaxis_title="Operator",
        yaxis_title="Total Listings",
        xaxis_tickangle=-35
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ======================================
    # DISTRICT-WISE PRICING
    # ======================================

    st.markdown("### District-wise Pricing Analysis")

    district_data = (
        filtered_df.groupby(
            ["district", "pricing_category"],
            dropna=False
        )
        .size()
        .reset_index(name="Total Listings")
    )

    fig = px.bar(
        district_data,
        x="district",
        y="Total Listings",
        color="pricing_category",
        barmode="stack",
        title="Pricing Categories by District",
        template=CHART_CONFIG["template"]
    )

    fig.update_layout(
        xaxis_tickangle=-40
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ======================================
    # PRICING DETAILS
    # ======================================

    st.markdown("### Pricing Details")

    pricing_details = (
        filtered_df["pricing"]
        .value_counts()
        .reset_index()
    )

    pricing_details.columns = [
        "Pricing Details",
        "Total Listings"
    ]

    st.dataframe(
        pricing_details,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ======================================
    # BUSINESS INSIGHTS
    # ======================================

    st.markdown("### Business Insights")

    public_percentage = (
        public_listings / total_listings * 100
    )

    unknown_percentage = (
        unknown_pricing / total_listings * 100
    )

    st.info(
        f"Public access listings: {public_percentage:.1f}% "
        "of the filtered dataset, based on explicitly identified "
        "public access categories."
    )

    st.warning(
        f"Pricing information is Unknown for "
        f"{unknown_pricing:,} listings "
        f"({unknown_percentage:.1f}%)."
    )

    st.success(
        f"Explicitly categorized pricing: "
        f"{paid_listings:,} Paid and "
        f"{free_listings:,} Free listings."
    )

    st.caption(
        "Note: Unknown pricing does not mean free charging. "
        "Unrecognized access values are retained as separate categories. "
        "These records describe infrastructure listings, not actual "
        "transactions or charging costs paid by customers."
    )

    # ======================================
    # DATA TABLE
    # ======================================

    st.markdown("### Detailed Access & Pricing Records")

    st.dataframe(
        filtered_df[
            [
                "name",
                "operator",
                "district",
                "access",
                "pricing",
                "pricing_category"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    # ======================================
    # CSV DOWNLOAD
    # ======================================

    csv = filtered_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="Download Access & Pricing Data",
        data=csv,
        file_name="delhi_ev_access_pricing.csv",
        mime="text/csv"
    )
