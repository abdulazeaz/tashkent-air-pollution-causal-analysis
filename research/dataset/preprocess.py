import pandas as pd
import numpy as np

AQ_PATH = "opendatatashkent_air_parameters_english.csv"
WEATHER_PATH = "weather-open-meteo-41.30N69.21E426m.csv"
OUTPUT_PATH = "trainingData.csv"

DATE_START = "2024-01-01"
DATE_END   = "2025-12-31"

# ── 1. Air quality ────────────────────────────────────────────────────────────
aq = pd.read_csv(AQ_PATH)
aq["Date"] = pd.to_datetime(aq["Date"])

# Filter date range
aq = aq[(aq["Date"] >= DATE_START) & (aq["Date"] <= DATE_END)]

# Drop rows where AQI or PM2.5 is NaN (but keep rows where only Precipitation is NaN)
aq = aq.dropna(subset=["AQI", "PM2.5"])

# Cap PM2.5 sensor outliers
aq["PM2.5"] = aq["PM2.5"].clip(upper=500.5)

# Daily average across all stations
aq_daily = aq.groupby("Date")[["AQI", "PM2.5"]].mean().reset_index()

# ── 2. Weather ────────────────────────────────────────────────────────────────
weather = pd.read_csv(WEATHER_PATH, skiprows=3)
weather = weather.rename(columns={
    "time":                              "Date",
    "temperature_2m_mean (°C)":          "temp_mean",
    "wind_speed_10m_mean (km/h)":        "wind_mean",
    "precipitation_sum (mm)":            "precip",
    "relative_humidity_2m_mean (%)":     "humidity_mean",
    "wind_direction_10m_dominant (°)":   "wind_dir",
})
weather["Date"] = pd.to_datetime(weather["Date"])
weather = weather[(weather["Date"] >= DATE_START) & (weather["Date"] <= DATE_END)]
weather = weather[["Date", "temp_mean", "wind_mean", "precip", "humidity_mean", "wind_dir"]]

# ── 3. Merge ──────────────────────────────────────────────────────────────────
df = pd.merge(aq_daily, weather, on="Date", how="inner")

# ── 4. Derive proxy variables ─────────────────────────────────────────────────
df["month"] = df["Date"].dt.month

df["season"] = df["month"].map({
    12: "winter", 1: "winter", 2: "winter",
    3: "spring", 4: "spring", 5: "spring",
    6: "summer", 7: "summer", 8: "summer",
    9: "autumn", 10: "autumn", 11: "autumn",
})

df["day_type"] = df["Date"].dt.dayofweek.apply(
    lambda x: "weekend" if x >= 5 else "weekday"
)

# Oct–Mar: heating season
df["heating_activity"] = df["month"].apply(
    lambda m: "active" if m in [10, 11, 12, 1, 2, 3] else "inactive"
)

# Oct–Mar: greenhouse season (same window)
df["greenhouse_activity"] = df["month"].apply(
    lambda m: "active" if m in [10, 11, 12, 1, 2, 3] else "inactive"
)

#── 5. Discretise continuous variables ───────────────────────────────────────

# Temperature (°C)
df["temperature"] = pd.cut(
    df["temp_mean"],
    bins=[-np.inf, 5, 20, np.inf],
    labels=["cold", "mild", "hot"]
)

# Wind speed (km/h)
df["wind_speed"] = pd.cut(
    df["wind_mean"],
    bins=[-np.inf, 10, 30, np.inf],
    labels=["calm", "moderate", "strong"]
)

# Precipitation (mm)
df["precipitation"] = pd.cut(
    df["precip"],
    bins=[-np.inf, 0, 5, np.inf],
    labels=["none", "light", "heavy"]
)

# Humidity (%)
df["humidity"] = pd.cut(
    df["humidity_mean"],
    bins=[-np.inf, 40, 70, np.inf],
    labels=["low", "medium", "high"]
)

# Wind direction — NE (22.5–67.5°) / W-SW (202.5–292.5°) / other
def classify_wind_dir(deg):
    if 22.5 <= deg <= 67.5:
        return "NE"
    elif 202.5 <= deg <= 292.5:
        return "W_SW"
    else:
        return "other"

df["wind_direction"] = df["wind_dir"].apply(classify_wind_dir)

# PM2.5 level — EPA breakpoints
df["pm25_level"] = pd.cut(
    df["PM2.5"],
    bins=[0, 12, 35.5, 55.5, 150.5, 250.5, 350.5, 500.5],
    labels=[
        "0-12", "12-35.5", "35.5-55.5",
        "55.5-150.5", "150.5-250.5",
        "250.5-350.5", "350.5-500.5"
    ],
    include_lowest=True
)

# AQI category — US EPA standard
df["aqi_category"] = pd.cut(
    df["AQI"],
    bins=[0, 50, 100, 150, 200, 300, 500],
    labels=[
        "good", "moderate",
        "unhealthy_for_sensitive_groups",
        "unhealthy", "very_unhealthy", "hazardous"
    ],
    include_lowest=True
)

# ── 6. Select final columns ───────────────────────────────────────────────────
final_cols = [
    "season",
    "day_type",
    "temperature",
    "wind_speed",
    "wind_direction",
    "precipitation",
    "humidity",
    "heating_activity",
    "greenhouse_activity",
    "pm25_level",
    "aqi_category",
]

df_final = df[final_cols].copy()

# ── 7. Handle remaining NaN (from pd.cut on any edge values) ─────────────────
print("Missing values before fill:")
print(df_final.isnull().sum())

df_final = df_final.dropna()

# ── 8. Export ─────────────────────────────────────────────────────────────────
df_final.to_csv(OUTPUT_PATH, index=False)
print(f"\nDone. Rows: {len(df_final)}, Columns: {len(df_final.columns)}")
print(df_final.head())
print("\nValue counts — aqi_category:")
print(df_final["aqi_category"].value_counts())
print("\nValue counts — pm25_level:")
print(df_final["pm25_level"].value_counts())
