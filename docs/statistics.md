# Aggregate dataset statistics

The counts were computed from the archived files during validation. Counts across products describe different units and can overlap.

| Archived product | Rows | Unit |
| --- | ---: | --- |
| Cross-source legacy snapshot | 55 | Event records |
| Weather summaries | 2,452 | 92 headquarters daily reports and 2,360 regional reports |
| Weather warning panel | 31,464 | Warning-type slots at 30-minute resolution |
| Expanded event corpus | 2,300 | Modeled event states at 10-minute increments |
| Tagged expansion inputs | 136 | Structured input rows |
| Separate holiday input | 2 | Holiday and festival input rows |

## Weather warning panel

| Month | All slots | Active slots | Generated no-warning slots |
| --- | ---: | ---: | ---: |
| August 2018 | 10,602 | 399 | 10,203 |
| September 2018 | 10,260 | 399 | 9,861 |
| October 2018 | 10,602 | 401 | 10,201 |
| Total | 31,464 | 1,199 | 30,265 |

## Tagged and expanded event categories

| Archived category | Tagged input rows | Saved expanded states |
| --- | ---: | ---: |
| Metro disruption | 17 | 289 |
| Extreme weather | 21 | 420 |
| Planned crowd event | 27 | 220 |
| Public holiday | 1 | 20 |
| Transport context | 33 | 627 |
| Public safety | 14 | 280 |
| Policy and service information | 7 | 140 |
| Irrelevant or routine | 16 | 304 |
| Total | 136 | 2,300 |

## Historical verification

- The 55 legacy rows have 42 distinct original event IDs. The 136 tagged inputs have 120 distinct original event IDs.
- Expanded states include 1,051 Peak, 925 Recovery and 324 Resolved rows. The labels are model outputs.
- Replay generated 2,620 states before filename overwrites. After 320 overwrites, all 2,300 saved payloads matched by expansion ID after removal of loader-only metadata. The archive and replay used different month-folder labels for 60 matching records.
