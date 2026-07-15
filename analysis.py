import pandas as pd

df = pd.read_csv("covid_data.csv")

covid = df[
    [
        "country",
        "continent",
        "cases",
        "deaths",
        "recovered",
        "active",
        "population"
    ]
]

print(covid.head())
print("\nMissing Values:")
print(covid.isnull().sum())
covid = covid.dropna()

print("\nRows after cleaning:")
print(covid.shape)
covid["Recovery Rate"] = (
    covid["recovered"] / covid["cases"]
) * 100
covid["Death Rate"] = (
    covid["deaths"] / covid["cases"]
) * 100
covid["Active Rate"] = (
    covid["active"] / covid["cases"]
) * 100
covid["Recovery Rate"] = covid["Recovery Rate"].round(2)
covid["Death Rate"] = covid["Death Rate"].round(2)
covid["Active Rate"] = covid["Active Rate"].round(2)
print(covid.head())
covid.to_csv("cleaned_covid_data.csv", index=False)

print("\nCleaned data saved successfully!")