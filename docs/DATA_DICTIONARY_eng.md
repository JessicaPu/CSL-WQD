# Data Field Documentation

Each HDF5 file corresponds to one lake and one water quality parameter. `N` denotes the number of samples; the first dimension of all sample arrays corresponds element by element. Fields are located at the file root, and nighttime light statistics are under `/nightlight_features/`.

## Basic Fields

| Path | Shape | Description |
| --- | --- | --- |
| `/data` | `(N, 8, 11, 11)` | Remote sensing patches; dimension order is sample, channel, height, width. The image dtype is uint16 for all files in this package. |
| `/value` | `(N,)` | Water quality label. Parameter names, analyte definitions, and units are given in the README; the chemical definition of identically named codes in different lakes must not be assumed to be the same. |
| `/date` | `(N,)` | Date string in `YYYY-MM-DD` format; no separate image overpass date field is provided. |
| `/location` | `(N, 2)` | `[latitude, longitude]` in decimal degrees. Consistent with the separate lat, long arrays in the Great Lakes data; the HDF5 files do not contain a unified CRS attribute. |
| `/lat`, `/long` | `(N,)` | Separate latitude and longitude provided in some files; general-purpose reading code can use location. |
| `/land_cover_gaussian_stats` | `(N,)` | Land cover Gaussian-weighted statistics string; each row resembles `{10: ..., 20: ...}`. Some values contain `np.float64(...)` literal text and are not standard JSON. |
| `/land_cover_dominant` | `(N,)` | Dominant land cover class, stored as the original string. |

The Lake Superior TP file does not contain the two land cover fields; all other files have them. Land cover strings should be parsed with a restricted numeric parser; the strings must not be treated directly as JSON or executed as code.

The channel order along the second dimension of the image array is **B02, B03, B04, B05, B06, B07, B08, B8A**, corresponding to blue, green, red, red edge 1, red edge 2, red edge 3, near-infrared, and narrow near-infrared, respectively. Python indices 0–7 correspond to these eight bands in order.

### Numeric Encoding

`/data` holds the integer stored values of the HLS bands; no reflectance scaling or model-input standardization has been applied. According to the [NASA HLS S30 product description](https://hls.gsfc.nasa.gov/products-description/s30/), valid, non-saturated pixels are converted to dimensionless surface reflectance by `reflectance = stored_value × 0.0001`; convert the array to a floating-point type before doing so. This conversion differs from per-image min–max normalization and mean–standard-deviation standardization.

### Zero Values and Missing Information

The image dtype is currently `uint16`. When signed imagery is written to an unsigned type, negative values are clipped to `0`; out-of-bounds extraction may also return all-zero patches. This means that valid zeros, clipped values, and possible fill values cannot be distinguished from the stored array alone, and negative values or original validity flags cannot be recovered by multiplying by the scale factor. The HDF5 files contain no per-pixel mask or unified NoData marker that could distinguish these cases, so one should not directly declare all `0`s valid or all invalid.

There are currently 10 all-zero patches across the 18 files; a sample-level keep flag can be generated with `(images != 0).any(axis=(1, 2, 3))`. This flag only excludes all-zero patches and does not guarantee that every pixel in the remaining patches is valid. Patches containing partial zeros still need to be handled according to the analysis goal.

## Contemporaneous Meteorology

Fields are named `/era5_<variable>_<statistic>`, each with shape `(N, 3, 3)`. The statistic suffixes are `max`, `mean`, and `min`. The spatial axes are the retained meteorological grid; a field name containing `mean` does not mean that spatial averaging has already been performed.

| Code | Common physical meaning |
| --- | --- |
| `t2m` | 2 m air temperature |
| `u10`, `v10` | u and v components of 10 m wind |
| `sp` | Surface pressure |
| `tp` | Total precipitation; the meteorological code tp and the water quality file TP are different concepts |
| `lmlt` | Lake mixed-layer temperature |
| `ro` | Runoff |
| `sro` | Surface runoff |
| `smlt` | Snowmelt |
| `ssr` | Surface net solar radiation |
| `ssrd` | Surface downward solar radiation |

Lake Ontario TN, TP, and NH3 have only the first five variables, i.e., 15 contemporaneous meteorological fields; the other files have 11 variables, i.e., 33 fields.

For the meaning of the variables, see the [Copernicus Climate Data Store](https://cds.climate.copernicus.eu/). The arrays do not fully provide unit and temporal aggregation boundary attributes, so one cannot assume from the variable code alone that values have been converted to degrees Celsius, millimetres, or daily mean fluxes.

## Lagged Meteorology

Lake Ontario TN, TP, and NH3 additionally contain:

| Path | Shape |
| --- | --- |
| `/era5_lag_1d` | `(N, 5)` |
| `/era5_lag_3d` | `(N, 5)` |
| `/era5_lag_7d` | `(N, 5)` |
| `/era5_lag_14d` | `(N, 5)` |

The dtype is `float32`, and each sample contains 20 lagged meteorological values in total. The arrays provide no per-column names, so the exact order of the five columns cannot be determined from the value ranges alone.

## Nighttime Lights

These are uniformly located under `/nightlight_features/`; the following nine fields are all `(N,)`:

| Field | Meaning |
| --- | --- |
| `min`, `max` | Minimum, maximum |
| `mean`, `median`, `std` | Mean, median, standard deviation |
| `sum` | Sum |
| `bright_pixels_ratio` | Ratio of bright pixels; the field attributes do not contain the specific threshold |
| `total_pixels`, `valid_pixels` | Total pixel count, valid pixel count |

The radiance units of the VIIRS DNB products are given in the [EOG official product description](https://eogdata.mines.edu/products/vnl/), typically nW·cm⁻²·sr⁻¹. Ratios, pixel counts, and window sums should be distinguished from single-pixel radiance; the bright-pixel threshold and the statistics window of each sample are not fully recorded in the field attributes.

## Field Availability and Reading

The optional fields differ among parameter files; check whether a field exists before reading it:

```python
import h5py

with h5py.File("data/Superior/TP.h5", "r") as dataset:
    labels = dataset["value"][:]
    land_cover = (
        dataset["land_cover_gaussian_stats"].asstr()[:]
        if "land_cover_gaussian_stats" in dataset
        else None
    )
```

Field paths, shapes, and dtypes can be inspected directly from the HDF5 files; for the file list and date ranges, see the [data catalog](CATALOG_eng.md).
