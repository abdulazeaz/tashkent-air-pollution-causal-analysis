```dot
graph CPDAGlearned_DIR_EDG {
    season -- temperature
    season -- wind_speed
    season -- precipitation
    season -- humidity
    season -- heating_activity
    season -- greenhouse_activity
    day_type -- pm25_level [dir=forward]
    temperature -- humidity
    temperature -- heating_activity
    temperature -- greenhouse_activity
    wind_speed -- temperature
    wind_direction -- pm25_level [dir=forward]
    precipitation -- pm25_level [dir=forward]
    humidity -- wind_direction
    humidity -- precipitation
    humidity -- pm25_level [dir=forward]
    heating_activity -- pm25_level [dir=forward]
    greenhouse_activity -- heating_activity
    greenhouse_activity -- pm25_level [dir=forward]
    pm25_level -- aqi_category [dir=forward]
}
```
