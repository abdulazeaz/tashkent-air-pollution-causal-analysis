```dot
digraph DAGlearned_DIR_EDG {
    season -> temperature
    season -> wind_speed
    season -> precipitation
    season -> humidity
    season -> heating_activity
    season -> greenhouse_activity
    day_type -> pm25_level
    temperature -> humidity
    temperature -> heating_activity
    temperature -> greenhouse_activity
    wind_speed -> temperature
    wind_direction -> pm25_level
    precipitation -> pm25_level
    humidity -> wind_direction
    humidity -> precipitation
    humidity -> pm25_level
    heating_activity -> pm25_level
    greenhouse_activity -> heating_activity
    greenhouse_activity -> pm25_level
    pm25_level -> aqi_category
}
```
