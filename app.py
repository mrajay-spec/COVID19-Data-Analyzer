import streamlit as st
import pandas as pd
from datetime import datetime

# Import chart functions
from charts import (
    top10_chart,
    world_map,
    country_bar,
    country_pie
)

# -----------------------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------------------
st.set_page_config(
    page_title="COVID-19 Data Analyzer",
    page_icon="🦠",
    layout="wide"
)

# -----------------------------------------------------
# LOAD CSS
# -----------------------------------------------------
def load_css():
    try:
        with open("assets/style.css") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )
    except:
        pass

load_css()

# -----------------------------------------------------
# LOAD DATA
# -----------------------------------------------------
df = pd.read_csv("cleaned_covid_data.csv")

# -----------------------------------------------------
# SIDEBAR
# -----------------------------------------------------
st.sidebar.title("🦠 Navigation")

option = st.sidebar.selectbox(
    "Choose a Page",
    [
        "Dashboard",
        "Country Analysis"
    ]
)

continent = st.sidebar.selectbox(
    "Filter by Continent",
    ["All"] + sorted(df["continent"].dropna().unique().tolist())
)

if continent != "All":
    df = df[df["continent"] == continent]

# -----------------------------------------------------
# TITLE
# -----------------------------------------------------
st.title("🦠 COVID-19 Data Analyzer")
st.markdown("### Real-Time COVID-19 Dashboard")

st.caption(
    f"Last Updated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
)

# =====================================================
# DASHBOARD
# =====================================================

if option == "Dashboard":

    st.header("🌍 Global Dashboard")

    # --------------------------------------------
    # Quick Statistics
    # --------------------------------------------

    st.subheader("📈 Quick Statistics")

    highest = df.loc[df["cases"].idxmax()]
    lowest = df.loc[df["cases"].idxmin()]
    highest_death = df.loc[df["deaths"].idxmax()]
    highest_recovery = df.loc[df["Recovery Rate"].idxmax()]

    col1, col2 = st.columns(2)

    col1.success(
        f"🏆 Highest Cases: {highest['country']} ({highest['cases']:,})"
    )

    col2.info(
        f"📉 Lowest Cases: {lowest['country']} ({lowest['cases']:,})"
    )

    col3, col4 = st.columns(2)

    col3.error(
        f"💀 Highest Deaths: {highest_death['country']} ({highest_death['deaths']:,})"
    )

    col4.success(
        f"💚 Highest Recovery Rate: {highest_recovery['country']} ({highest_recovery['Recovery Rate']}%)"
    )

    st.divider()

    # --------------------------------------------
    # Search Country
    # --------------------------------------------

    search = st.text_input("🔍 Search Country")

    if search:

        result = df[
            df["country"].str.contains(
                search,
                case=False
            )
        ]

        st.dataframe(result)

    # --------------------------------------------
    # Summary Cards
    # --------------------------------------------

    total_cases = int(df["cases"].sum())
    total_deaths = int(df["deaths"].sum())
    total_recovered = int(df["recovered"].sum())
    total_active = int(df["active"].sum())

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Cases",
        f"{total_cases:,}"
    )

    c2.metric(
        "Total Deaths",
        f"{total_deaths:,}"
    )

    c3.metric(
        "Recovered",
        f"{total_recovered:,}"
    )

    c4.metric(
        "Active Cases",
        f"{total_active:,}"
    )

    st.divider()

    # --------------------------------------------
    # Dataset
    # --------------------------------------------

    st.subheader("📋 COVID Dataset")

    st.dataframe(df)

    st.download_button(
        label="📥 Download Dataset",
        data=df.to_csv(index=False),
        file_name="covid_data.csv",
        mime="text/csv"
    )

    st.divider()

    # --------------------------------------------
    # Top 10 Countries
    # --------------------------------------------

    st.subheader("📊 Top 10 Countries by Cases")

    st.plotly_chart(
        top10_chart(df),
        width="stretch"
    )

    st.divider()

    # --------------------------------------------
    # World Map
    # --------------------------------------------

    st.subheader("🌍 Worldwide COVID Cases")

    st.plotly_chart(
        world_map(df),
        width="stretch"
    )

    st.divider()

    # --------------------------------------------
    # About Project
    # --------------------------------------------

    st.markdown("## ℹ️ About This Project")

    st.write("""
This dashboard provides an interactive analysis of COVID-19 data collected from around the world.

### Features
- 🌍 Global Dashboard
- 📊 Country Analysis
- 📈 Interactive Charts
- 🌎 World Map
- 📥 Download Dataset
- 🔍 Search Country
- 🌐 Continent Filter

### Technologies Used
- Python
- Pandas
- Plotly
- Streamlit

### Developed By
Ajay Kumar Behera
""")

# =====================================================
# COUNTRY ANALYSIS
# =====================================================

elif option == "Country Analysis":

    st.header("🏥 Country Analysis")

    country = st.selectbox(
        "Select Country",
        sorted(df["country"].tolist())
    )

    selected = df[
        df["country"] == country
    ]

    st.subheader(country)

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Cases",
        f"{int(selected['cases'].values[0]):,}"
    )

    c2.metric(
        "Deaths",
        f"{int(selected['deaths'].values[0]):,}"
    )

    c3.metric(
        "Recovered",
        f"{int(selected['recovered'].values[0]):,}"
    )

    c4, c5, c6 = st.columns(3)

    c4.metric(
        "Active",
        f"{int(selected['active'].values[0]):,}"
    )

    c5.metric(
        "Recovery Rate",
        f"{selected['Recovery Rate'].values[0]} %"
    )

    c6.metric(
        "Death Rate",
        f"{selected['Death Rate'].values[0]} %"
    )

    st.divider()

    st.subheader("📊 Country Statistics")

    st.plotly_chart(
        country_bar(selected, country),
        width="stretch"
    )

    st.divider()

    st.subheader("🥧 Cases Distribution")

    st.plotly_chart(
        country_pie(selected, country),
        width="stretch"
    )

    st.divider()

    st.subheader("📋 Country Dataset")

    st.dataframe(selected)