# Categorisation Rules

## Meteorological

| Variable           | Rule                                                        | States                   |
| ------------------ | ----------------------------------------------------------- | ------------------------ |
| **Temperature**    | temp_mean < 5°C → cold; 5–20°C → mild; > 20°C → hot         | cold / mild / hot        |
| **Wind speed**     | wind_mean < 10 km/h → calm; 10–30 → moderate; > 30 → strong | calm / moderate / strong |
| **Wind direction** | 22.5°–67.5° → NE; 202.5°–292.5° → W_SW; all else → other    | NE / W_SW / other        |
| **Precipitation**  | 0 mm → none; 0–5 mm → light; > 5 mm → heavy                 | none / light / heavy     |
| **Humidity**       | humidity_mean < 40% → low; 40–70% → medium; > 70% → high    | low / medium / high      |

## Derived from Date

| Variable                  | Rule                                                                                   | States                            |
| ------------------------- | -------------------------------------------------------------------------------------- | --------------------------------- |
| **Season**                | Dec/Jan/Feb → winter; Mar/Apr/May → spring; Jun/Jul/Aug → summer; Sep/Oct/Nov → autumn | winter / spring / summer / autumn |
| **Day type**              | Mon–Fri → weekday; Sat–Sun → weekend                                                   | weekday / weekend                 |
| **Heating activity**      | Oct–Mar → active; Apr–Sep → inactive                                                   | active / inactive                 |
| **Greenhouse activity**   | Oct–Mar → active; Apr–Sep → inactive                                                   | active / inactive                 |

## Outcomes

| Variable         | Rule                                                                                                                                                       | States       |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| **PM2.5 level**  | EPA breakpoints (µg/m³): 0–12 / 12–35.5 / 35.5–55.5 / 55.5–150.5 / 150.5–250.5 / 250.5–350.5 / 350.5–500.5                                                 | 7 bins       |
| **AQI category** | EPA standard: 0–50 → good; 51–100 → moderate; 101–150 → unhealthy_for_sensitive_groups; 151–200 → unhealthy; 201–300 → very_unhealthy; 301–500 → hazardous | 6 categories |

> **Note:** PM2.5 values were capped at 500.5 µg/m³ before binning to remove sensor outliers. All weather variables use daily means from Open-Meteo.
