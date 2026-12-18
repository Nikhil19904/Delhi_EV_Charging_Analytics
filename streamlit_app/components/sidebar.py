
import streamlit as st


def render_filters(data):

    st.markdown("### Dashboard Filters")

    districts = sorted({
        row["district"]
        for row in data
        if row["district"]
    })

    operators = sorted({
        row["operator"]
        for row in data
        if row["operator"]
    })

    networks = sorted({
        row["network"]
        for row in data
        if row["network"]
    })

    col1, col2, col3 = st.columns(3)

    with col1:
        selected_districts = st.multiselect(
            "Select Districts",
            districts,
            key="filter_districts"
        )

    with col2:
        selected_operators = st.multiselect(
            "Select Operators",
            operators,
            key="filter_operators"
        )

    with col3:
        selected_networks = st.multiselect(
            "Select Networks",
            networks,
            key="filter_networks"
        )

    return (
        selected_districts,
        selected_operators,
        selected_networks
    )
