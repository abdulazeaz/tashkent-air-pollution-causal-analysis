


> *Discuss the research area and the data set you have prepared, along with pointers to your data sources. Screen-capture part of the final version of your data set and present it here as a Figure. For example, if your data set contains 15 variables and 1,000 samples, you could present the first 10 columns and a small part of the sample size. Explain why you considered this data set to be suitable for structure learning, and what questions you expect a structure learning algorithm to answer.*

**\[Maximum number of words: 150\]**
**\[Marks: 10\]**

Uzbekistan has been one of the top 10 polluted countries in 2025. Tashkent its capital city has been the most polluted city on the planet for several days and tend to stay on top charts of air quality especially in November 2025, when actual air quality crisis has occurred. 

Many experts link the cause of the air pollution with several factors, including natural dry climate of the region, season, traffic, greenhouse emissions, precipitation etc. 

However, most activists and the population tend to be sceptic about the causes that are presented by government officials. And actually this is a mostly debated topic. If one say that it is a cause of transport vehicles, one say that it is mostly because of the double greenhouse ring around Tashkent that constantly burning non-eco-friendly fuel like mazut, coal or gas. Or there is also view that quick temperature inversions cause anomalies in deserts and cause this kind of air pollution, and surprisingly the government officials called it normal. [[expert_review]] [[eco_committee]] [[Dataset - Info Gathering]]

On November 20, 2025 Tashkent was in the first place of most polluted cities. The concentration of PM2.5 has jumped by 3.4 times than WHO standards on air quality.

Therefore, with this research, I want to try to find actual causal links for this very important environmental aspect.
_![](https://cdn.shopify.com/s/files/1/0065/4780/0182/files/MAP_Tashkent_11_20_25.jpg?v=1763623130)_Source: Air quality map of Tashkent, Uzbekistan as of November 20, 2025. Source: IQAir._
_![](https://cdn.shopify.com/s/files/1/0065/4780/0182/files/LR_Tashkent_11_20_25.jpg?v=1763623131)_Source: Tashkent, Uzbekistan ranked as the 3rd most polluted major city as of November 20, 2025. Source: IQAir._

[![Qo'llanma: Havo ifloslanganda nima qilish va qilmaslik kerak? – O'zbekiston  yangiliklari – Gazeta](https://www.gazeta.uz/media/img/2025/11/ddnd5g0g4q74d8pgwva17641395543423_b.webp)
_Source: Gazeta.uz_

![](https://storage.kun.uz/source/11/ouh0NTLvm43jhek8YPbrA9VVQ68ICZOT.jpg)
_Source: Kun.uz_

My dataset is a combination of two open datasets: first, Tashkent Open Data Center (opendata.tashkent.uz) for Air Quality data and Open Meteo (open-meteo.com) for weather data. Both datasets were hourly initially, and they were grouped by day aggregating the values with average. 
Dataset represents a two year period between January 2024 and December 2025. 
After discretisation the following variables were extracted:
[[shortlist_variables]]
[[categorization_rules]]

Before discretisation the sample size were  257108 rows × 8 columns for AQI dataset, whereas for Weather Data it was 735 rows × 18 columns.

After discretization the sample shape is 730 rows × 12 columns. Discretization rules are indicated in [[categorization_rules]].

![[Pasted image 20260418050835.png]]
_Dataset Shape_

What questions you expect it to answer:                                                                           
  - Which factors causally drive PM2.5 levels in Tashkent?                                                          
  - Does seasonal heating activity have a stronger causal effect than meteorological factors like wind speed?       
  - What is the dominant causal pathway to hazardous AQI?