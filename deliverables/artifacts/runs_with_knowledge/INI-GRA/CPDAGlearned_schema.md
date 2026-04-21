```dot
graph CPDAGlearned_INI_GRA {
    season -- temperature
    season -- wind_speed
    season -- wind_direction
    season -- humidity
    season -- heating_activity
    day_type -- pm25_level [dir=forward]
    wind_speed -- pm25_level [dir=forward]
    wind_direction -- pm25_level [dir=forward]
    precipitation -- season
    precipitation -- humidity
    precipitation -- pm25_level [dir=forward]
    humidity -- heating_activity
    humidity -- pm25_level [dir=forward]
    heating_activity -- temperature
    heating_activity -- greenhouse_activity
    heating_activity -- pm25_level [dir=forward]
    greenhouse_activity -- pm25_level [dir=forward]
    pm25_level -- aqi_category [dir=forward]
}
```
