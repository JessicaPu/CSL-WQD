# Data Catalog

Each file corresponds to one lake and one parameter; the sample count is the length of the first array dimension. Different parameters may share observation events, so the total sample count does not represent independent field sampling events.

| Lake | Parameter | Samples | Date range | Contemporaneous meteorological values / sample | Lagged meteorological values / sample | Land cover |
| --- | --- | ---: | --- | ---: | ---: | --- |
| Erie | [CAC](../data/Erie/CAC.h5) | 67 | 2017-05-11 to 2024-08-12 | 297 | 0 | Available |
| Erie | [NH3](../data/Erie/NH3.h5) | 165 | 2017-05-08 to 2024-04-19 | 297 | 0 | Available |
| Erie | [SDD](../data/Erie/SDD.h5) | 101 | 2017-05-11 to 2024-08-22 | 297 | 0 | Available |
| Erie | [TN](../data/Erie/TN.h5) | 169 | 2017-05-08 to 2024-08-15 | 297 | 0 | Available |
| Erie | [TP](../data/Erie/TP.h5) | 147 | 2017-05-08 to 2024-08-15 | 297 | 0 | Available |
| Erie | [Turb](../data/Erie/Turb.h5) | 169 | 2017-05-08 to 2024-08-15 | 297 | 0 | Available |
| Ontario | [CAC](../data/Ontario/CAC.h5) | 18 | 2016-04-28 to 2023-04-18 | 297 | 0 | Available |
| Ontario | [NH3](../data/Ontario/NH3.h5) | 134 | 2016-04-25 to 2023-04-18 | 135 | 20 | Available |
| Ontario | [SDD](../data/Ontario/SDD.h5) | 86 | 2016-04-25 to 2023-04-18 | 297 | 0 | Available |
| Ontario | [TN](../data/Ontario/TN.h5) | 175 | 2016-04-25 to 2023-04-18 | 135 | 20 | Available |
| Ontario | [TP](../data/Ontario/TP.h5) | 173 | 2016-04-25 to 2023-04-18 | 135 | 20 | Available |
| Ontario | [Turb](../data/Ontario/Turb.h5) | 154 | 2016-04-25 to 2023-04-18 | 297 | 0 | Available |
| Superior | [CAC](../data/Superior/CAC.h5) | 27 | 2016-08-03 to 2024-09-17 | 297 | 0 | Available |
| Superior | [NH3](../data/Superior/NH3.h5) | 47 | 2019-05-22 to 2024-06-18 | 297 | 0 | Available |
| Superior | [SDD](../data/Superior/SDD.h5) | 74 | 2016-08-03 to 2024-09-23 | 297 | 0 | Available |
| Superior | [TN](../data/Superior/TN.h5) | 168 | 2016-08-03 to 2024-09-23 | 297 | 0 | Available |
| Superior | [TP](../data/Superior/TP.h5) | 168 | 2016-08-03 to 2024-09-23 | 297 | 0 | Not provided |
| Superior | [Turb](../data/Superior/Turb.h5) | 168 | 2016-08-03 to 2024-09-23 | 297 | 0 | Available |

18 files and 2,210 parameter samples in total. All files contain remote sensing patches, labels, dates, locations, and nighttime light statistics. The meteorological counts are the number of stored values and include the 3×3 grid; the dimensions after spatial aggregation will differ. For field definitions, see the [data field documentation](DATA_DICTIONARY_eng.md).
