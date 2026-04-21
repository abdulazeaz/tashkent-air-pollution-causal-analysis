```dot
digraph DAGlearned_INI_GRA {
    season -> temperature
    season -> wind_speed
    season -> wind_direction
    season -> humidity
    season -> heating_activity
    day_type -> pm25_level
    wind_speed -> pm25_level
    wind_direction -> pm25_level
    precipitation -> season
    precipitation -> humidity
    precipitation -> pm25_level
    humidity -> heating_activity
    humidity -> pm25_level
    heating_activity -> temperature
    heating_activity -> greenhouse_activity
    heating_activity -> pm25_level
    greenhouse_activity -> pm25_level
    pm25_level -> aqi_category
}
```
