
import streamlit as st


def render_filters(data):

    st.sidebar.divider()
    st.sidebar.subheader("Dashboard Filters")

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

    selected_districts = st.sidebar.multiselect(
        "Select Districts",
        districts
    )

    selected_operators = st.sidebar.multiselect(
        "Select Operators",
        operators
    )

    selected_networks = st.sidebar.multiselect(
        "Select Networks",
        networks
    )

    return (
        selected_districts,
        selected_operators,
        selected_networks
    )
