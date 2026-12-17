
import streamlit as st


def render_kpi_cards(kpis):

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("Total Station Listings", kpis["total_stations"], "⚡"),
        ("Unique Operators", kpis["total_operators"], "🏢"),
        ("Districts Covered", kpis["total_districts"], "📍"),
        ("Networks", kpis["total_networks"], "🌐"),
    ]

    for col, (label, value, icon) in zip(
        [col1, col2, col3, col4], metrics
    ):
        with col:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-icon">{icon}</div>
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value">{value:,}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
