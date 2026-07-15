import pandas as pd
import plotly.express as px

df = pd.read_csv("cleaned_covid_data.csv")

top10 = df.sort_values("cases", ascending=False).head(10)

fig = px.bar(
    top10,
    x="country",
    y="cases",
    color="continent",
    text="cases",
    title="Top 10 Countries by COVID Cases"
)

fig.update_traces(textposition="outside")

fig.update_layout(
    xaxis_title="Country",
    yaxis_title="Total Cases",
    title_x=0.5
)

fig.show()
fig = px.pie(
    top10,
    names="country",
    values="cases",
    title="Top 10 Countries by COVID Cases"
)

fig.show()
fig = px.scatter(
    df,
    x="cases",
    y="deaths",
    color="continent",
    hover_name="country",
    size="population",
    title="Cases vs Deaths"
)

fig.show()
top10 = df.sort_values("Recovery Rate", ascending=False).head(10)

fig = px.line(
    top10,
    x="country",
    y="Recovery Rate",
    markers=True,
    title="Top Recovery Rate Countries"
)

fig.show()
fig = px.choropleth(
    df,
    locations="country",
    locationmode="country names",
    color="cases",
    hover_name="country",
    title="Worldwide COVID Cases"
)

fig.show()