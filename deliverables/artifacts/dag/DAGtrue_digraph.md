
```dot
digraph {
    season -> temperature
    season -> heating_activity
    season -> greenhouse_activity
    season -> precipitation
    season -> humidity
    season -> wind_speed
    season -> wind_direction
    temperature -> heating_activity
    temperature -> greenhouse_activity
    humidity -> pm25_level
    wind_speed -> pm25_level
    wind_direction -> pm25_level
    precipitation -> pm25_level
    heating_activity -> pm25_level
    greenhouse_activity -> pm25_level
    pm25_level -> aqi_category
    day_type -> pm25_level
}
```
