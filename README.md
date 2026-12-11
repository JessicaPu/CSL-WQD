# CSL WQD

**Collaborative Sensing Laboratory Water Quality Dataset**

[Dataset website](https://jessicapu.github.io/CSL-WQD/) · [中文说明](README_zh.md) · [Download dataset](https://github.com/JessicaPu/CSL-WQD/archive/refs/heads/main.zip)

CSL WQD is a multilake multimodal water quality dataset released by the **Collaborative Sensing Laboratory (CSL)**. WQD stands for Water Quality Dataset.

This dataset covers Lake Erie, Lake Ontario, and Lake Superior in the North American Great Lakes. It provides water quality observations together with environmental information such as remote sensing imagery, meteorology, land cover, and nighttime lights, and can be used for water quality remote sensing retrieval, multimodal learning, and cross-lake model evaluation.

The data are stored in HDF5 format, organized by "lake / water quality parameter", comprising **18 files and 2,210 parameter samples** in total, with dates ranging from **2016 to 2024**. Each sample consists of a water quality label, date, location, an eight-channel remote sensing image patch, and the available environmental features.

## Data Coverage

| Lake | Directory | CAC / Chl-a | NH3 | SDD | TN | TP | Turb | Total rows |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Lake Erie | `data/Erie/` | 67 | 165 | 101 | 169 | 147 | 169 | 818 |
| Lake Ontario | `data/Ontario/` | 18 | 134 | 86 | 175 | 173 | 154 | 740 |
| Lake Superior | `data/Superior/` | 27 | 47 | 74 | 168 | 168 | 168 | 652 |

The values in the table are the number of samples in each parameter file. Different parameters may correspond to the same station, date, or image, so the totals do not represent independent field sampling events. Lake Ontario covers 2016–2023, Lake Erie covers 2017–2024, and Lake Superior covers 2016–2024. For the date range and environmental feature coverage of each file, see the [data catalog](docs/CATALOG_eng.md).

## Water Quality Parameters

| File name | Parameter | Unit |
| --- | --- | --- |
| `CAC.h5` | Chlorophyll-a | μg/L |
| `NH3.h5` | Ammonia nitrogen (NH₃–N) | mg N/L |
| `SDD.h5` | Secchi disk depth | m |
| `TN.h5` | Nitrogen indicator, see the definition below | mg N/L |
| `TP.h5` | Total phosphorus | mg P/L |
| `Turb.h5` | Turbidity | NTU |

`TN` is a file identifier. For Lake Ontario, this metric corresponds to **filtered total Kjeldahl nitrogen (filtered TKN)** and is not equivalent to total nitrogen; cross-lake analyses should distinguish between the specific analyte definitions. The file names themselves do not contain complete monitoring information such as sampling depth, filtration conditions, or analytical method.

## Data Organization

The main files are as follows:

```text
.
├── README.md
├── README_zh.md
├── data/
│   ├── Erie/
│   ├── Ontario/
│   └── Superior/
└── docs/
    ├── CATALOG_eng.md         # Number of samples, date ranges, and feature coverage
    └── DATA_DICTIONARY_eng.md # Field definitions, data types, and array shapes
```

Each of the three lake directories contains `CAC.h5`, `NH3.h5`, `SDD.h5`, `TN.h5`, `TP.h5`, and `Turb.h5`. Within a file, the sample arrays correspond element by element along the first dimension. For detailed field definitions, see the [data field documentation](docs/DATA_DICTIONARY_eng.md).

| Path | Shape | Content |
| --- | --- | --- |
| `/data` | `(N, 8, 11, 11)` | Remote sensing patches, ordered as sample, channel, height, width; dtype is `uint16` |
| `/value` | `(N,)` | Water quality label |
| `/date` | `(N,)` | Date string in `YYYY-MM-DD` format |
| `/location` | `(N, 2)` | Location, column order is `[latitude, longitude]` |
| `/era5_<variable>_<statistic>` | `(N, 3, 3)` | Meteorological feature grid |
| `/land_cover_gaussian_stats` | `(N,)` | Land cover weighted statistics string, available for some files |
| `/land_cover_dominant` | `(N,)` | Dominant land cover class, available for some files |
| `/nightlight_features/` | Each field is `(N,)` | Nighttime light statistics |

`N` is the number of samples in that file.

## Remote Sensing Image Bands

The image array `/data` has shape `(N, 8, 11, 11)`. The eight channels along the second dimension are ordered as follows:

| Channel index (1-based) | Band | Spectral range |
| --- | --- | --- |
| 1 | B02 | Blue |
| 2 | B03 | Green |
| 3 | B04 | Red |
| 4 | B05 | Red Edge 1 |
| 5 | B06 | Red Edge 2 |
| 6 | B07 | Red Edge 3 |
| 7 | B08 | Near-infrared |
| 8 | B8A | Narrow near-infrared |

When indexing from 0 in Python, `images[:, 0, :, :]` corresponds to B02 and `images[:, 7, :, :]` corresponds to B8A.

## Meteorological and Environmental Features

| File scope | Contemporaneous meteorology | Lagged meteorology | Meteorological values stored per row |
| --- | --- | --- | ---: |
| Lake Ontario TN, TP, NH3 | 5 variables × 3 statistics × 3×3 grid | 4 windows × 5 columns | 135 + 20 = 155 |
| The other 15 files | 11 variables × 3 statistics × 3×3 grid | Not provided | 297 |

The counts in the table refer to the stored grid values; the feature dimensions after spatial aggregation will differ. The base meteorological variables include 2 m air temperature, the two components of 10 m wind, surface pressure, and total precipitation; the 11-variable configuration additionally includes lake mixed-layer temperature, runoff, surface runoff, snowmelt, and solar radiation. The statistic suffixes are `max`, `mean`, and `min`.

## Quick Start

Python 3.10 or newer is required, along with `h5py` and `numpy`:

```bash
python -m pip install h5py numpy
```

To read a parameter file from the dataset root directory:

```python
import h5py

with h5py.File("data/Ontario/TN.h5", "r") as dataset:
    images = dataset["data"][:]              # (175, 8, 11, 11), raw stored values
    labels = dataset["value"][:]            # (175,)
    dates = dataset["date"].asstr()[:]       # YYYY-MM-DD
    locations = dataset["location"][:]      # (175, 2), [latitude, longitude]
    temperature = dataset["era5_t2m_mean"][:]  # (175, 3, 3)
    lagged = dataset["era5_lag_7d"][:]       # (175, 5), original column order preserved
    nightlight = dataset["nightlight_features/mean"][:]

print(images.shape, labels.shape, locations.shape)
```

This example outputs `(175, 8, 11, 11)`, `(175,)`, and `(175, 2)`.

## Usage Notes

- The optional fields differ among parameter files. Before reading, you can check whether a field exists with `"field_name" in dataset`.
- The same station on the same day may have multiple image patches. When evaluating models, it is recommended to split the data by station or sampling event, so that the same event does not appear in both the training and test sets.
- The data package does not include predefined training, validation, and test splits, nor does it include independent image scene IDs, precise overpass times, sampling depths, or QA masks.

## Official Data Sources

| Data component | Provider / Product | Official page |
| --- | --- | --- |
| Water quality observations | Environment and Climate Change Canada (ECCC), Great Lakes water quality monitoring data | [Canada Open Data Portal](https://open.canada.ca/data/en/dataset/4497ebe5-f45e-4b13-9e98-e9edd016fc66) |
| Remote sensing imagery | NASA Harmonized Landsat and Sentinel-2 (HLS) S30 | [NASA HLS](https://hls.gsfc.nasa.gov/) |
| Meteorology | ECMWF / Copernicus ERA5 reanalysis products | [Climate Data Store](https://cds.climate.copernicus.eu/) |
| Land cover | GlobeLand30 global land cover data | [GlobeLand30](https://www.globallandcover.com/) |
| Nighttime lights | VIIRS DNB nighttime light products, Earth Observation Group | [EOG nighttime lights data](https://eogdata.mines.edu/products/vnl/) |

This dataset contains information licensed under the [Open Government Licence – Canada](https://open.canada.ca/en/open-government-licence-canada/). When using and redistributing the relevant data, please comply with the license and attribution requirements of each data provider; when citing the data, please indicate the lakes, parameters, and corresponding data sources used.
