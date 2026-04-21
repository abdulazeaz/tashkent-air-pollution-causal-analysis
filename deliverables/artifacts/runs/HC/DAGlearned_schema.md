```dot
digraph DAGlearned_HC {
    season -> temperature
    season -> heating_activity
    temperature -> humidity
    temperature -> heating_activity
    humidity -> wind_direction
    humidity -> precipitation
    heating_activity -> greenhouse_activity
    greenhouse_activity -> pm25_level
    pm25_level -> aqi_category
    aqi_category -> wind_speed
}
```
