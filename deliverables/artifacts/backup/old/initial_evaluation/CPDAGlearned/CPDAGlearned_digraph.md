
```dot
digraph {
    season -> temperature [arrowhead=none];
    season -> heating_activity [arrowhead=none];
    temperature -> humidity [arrowhead=none];
    temperature -> heating_activity [arrowhead=none];
    humidity -> wind_direction [arrowhead=none];
    humidity -> precipitation [arrowhead=none];
    heating_activity -> greenhouse_activity [arrowhead=none];
    greenhouse_activity -> pm25_level [arrowhead=none];
    pm25_level -> aqi_category [arrowhead=none];
    aqi_category -> wind_speed [arrowhead=none];
}
```
