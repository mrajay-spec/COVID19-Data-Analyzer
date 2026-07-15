import plotly.express as px
import pandas as pd


def top10_chart(df):

    top10 = df.sort_values(
        "cases",
        ascending=False
    ).head(10)

    fig = px.bar(
        top10,
        x="country",
        y="cases",
        color="continent",
        text="cases",
        title="Top 10 Countries by Cases"
    )

    return fig


def world_map(df):

    fig = px.choropleth(
        df,
        locations="country",
        locationmode="country names",
        color="cases",
        hover_name="country",
        title="Worldwide COVID Cases"
    )

    return fig


def country_bar(selected, country):

    fig = px.bar(
        selected,
        x="country",
        y=["cases", "deaths", "recovered", "active"],
        barmode="group",
        title=f"COVID Statistics for {country}"
    )

    return fig


def country_pie(selected, country):

    pie_data = pd.DataFrame({
        "Category": [
            "Recovered",
            "Deaths",
            "Active"
        ],
        "Count": [
            selected["recovered"].values[0],
            selected["deaths"].values[0],
            selected["active"].values[0]
        ]
    })

    fig = px.pie(
        pie_data,
        names="Category",
        values="Count",
        title=f"COVID Distribution in {country}"
    )

    return fig