# CSL WQD · 多湖泊多模态水质数据集

[数据集网站](https://jessicapu.github.io/CSL-WQD/) · [English](README.md) · [下载全部数据](https://github.com/JessicaPu/CSL-WQD/archive/refs/heads/main.zip)

Collaborative Sensing Laboratory Water Quality Dataset

CSL WQD 是融合感知实验室（Collaborative Sensing Laboratory，CSL）发布的多湖泊多模态水质数据集；WQD 表示 Water Quality Dataset。

本数据集覆盖北美五大湖中的伊利湖、安大略湖和苏必利尔湖，提供水质观测与遥感影像、气象、土地覆盖及夜间灯光等环境信息，可用于水质遥感反演、多模态学习和跨湖泊模型评估。

数据采用 HDF5 格式，按“湖泊 / 水质参数”组织，共 **18 个文件、2,210 条参数样本**，日期范围为 **2016—2024 年**。每条样本由水质标签、日期、位置、八通道遥感图块及可用的环境特征组成。

## 数据覆盖

| 湖泊 | 目录 | CAC / Chl-a | NH3 | SDD | TN | TP | Turb | 总行数 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 伊利湖 Lake Erie | `data/Erie/` | 67 | 165 | 101 | 169 | 147 | 169 | 818 |
| 安大略湖 Lake Ontario | `data/Ontario/` | 18 | 134 | 86 | 175 | 173 | 154 | 740 |
| 苏必利尔湖 Lake Superior | `data/Superior/` | 27 | 47 | 74 | 168 | 168 | 168 | 652 |

表中数值为各参数文件的样本数。不同参数可能对应同一站点、日期或影像，合计数不代表独立实地采样次数。安大略湖覆盖 2016—2023 年，伊利湖覆盖 2017—2024 年，苏必利尔湖覆盖 2016—2024 年。各文件的日期范围与环境特征覆盖见[数据清单](docs/CATALOG.md)。

## 水质参数

| 文件名 | 参数 | 单位 |
| --- | --- | --- |
| `CAC.h5` | 叶绿素 a（Chlorophyll-a） | μg/L |
| `NH3.h5` | 氨氮（NH₃–N） | mg N/L |
| `SDD.h5` | 塞氏盘深度（Secchi disk depth） | m |
| `TN.h5` | 氮指标，具体定义见下文 | mg N/L |
| `TP.h5` | 总磷（Total phosphorus） | mg P/L |
| `Turb.h5` | 浊度（Turbidity） | NTU |

`TN` 是文件标识。安大略湖的该指标对应**过滤总凯氏氮（filtered total Kjeldahl nitrogen，filtered TKN）**，不等同于总氮；跨湖泊分析时应区分具体分析物定义。文件名本身不包含采样深度、过滤条件或分析方法等完整监测信息。

## 数据组织

主要文件如下：

```text
.
├── README.md
├── README_zh.md
├── data/
│   ├── Erie/
│   ├── Ontario/
│   └── Superior/
└── docs/
    ├── CATALOG.md             # 样本数、日期范围与特征覆盖
    └── DATA_DICTIONARY.md     # 字段定义、数据类型与数组形状
```

三个湖泊目录均包含 `CAC.h5`、`NH3.h5`、`SDD.h5`、`TN.h5`、`TP.h5` 和 `Turb.h5`。同一文件的样本数组按第一维一一对应，详细字段定义见[数据字段说明](docs/DATA_DICTIONARY.md)。

| 路径 | 形状 | 内容 |
| --- | --- | --- |
| `/data` | `(N, 8, 11, 11)` | 遥感图块，依次为样本、通道、高、宽，dtype 为 `uint16` |
| `/value` | `(N,)` | 水质标签 |
| `/date` | `(N,)` | 日期字符串，格式为 `YYYY-MM-DD` |
| `/location` | `(N, 2)` | 位置，列顺序为 `[纬度, 经度]` |
| `/era5_<变量>_<统计量>` | `(N, 3, 3)` | 气象特征网格 |
| `/land_cover_gaussian_stats` | `(N,)` | 土地覆盖加权统计字符串，部分文件可用 |
| `/land_cover_dominant` | `(N,)` | 主导土地覆盖类别，部分文件可用 |
| `/nightlight_features/` | 各字段为 `(N,)` | 夜间灯光统计量 |

`N` 为该文件的样本数。

## 遥感影像波段

影像数组 `/data` 的形状为 `(N, 8, 11, 11)`，第二维的八个通道按以下顺序排列：

| 通道序号（从 1 开始） | 波段 | 光谱范围 |
| --- | --- | --- |
| 1 | B02 | 蓝光 |
| 2 | B03 | 绿光 |
| 3 | B04 | 红光 |
| 4 | B05 | 红边 1 |
| 5 | B06 | 红边 2 |
| 6 | B07 | 红边 3 |
| 7 | B08 | 近红外 |
| 8 | B8A | 窄近红外 |

使用 Python 从 0 开始索引时，`images[:, 0, :, :]` 对应 B02，`images[:, 7, :, :]` 对应 B8A。

## 气象与环境特征

| 文件范围 | 即时气象 | 滞后气象 | 每行存储的气象数值数 |
| --- | --- | --- | ---: |
| 安大略湖 TN、TP、NH3 | 5 变量 × 3 统计量 × 3×3 网格 | 4 个窗口 × 5 列 | 135 + 20 = 155 |
| 其他 15 份文件 | 11 变量 × 3 统计量 × 3×3 网格 | 未提供 | 297 |

表中计数对应存储的网格数值，空间聚合后的特征维度会不同。基础气象变量包括 2 m 气温、10 m 风的两个分量、地表气压和总降水；11 变量配置还包含湖泊混合层温度、径流、地表径流、融雪及太阳辐射。统计量后缀为 `max`、`mean`、`min`。

## 快速开始

需要 Python 3.10 或更新版本，以及 `h5py`、`numpy`：

```bash
python -m pip install h5py numpy
```

在数据集根目录读取一个参数文件：

```python
import h5py

with h5py.File("data/Ontario/TN.h5", "r") as dataset:
    images = dataset["data"][:]              # (175, 8, 11, 11)，原始存储值
    labels = dataset["value"][:]            # (175,)
    dates = dataset["date"].asstr()[:]       # YYYY-MM-DD
    locations = dataset["location"][:]      # (175, 2)，[纬度, 经度]
    temperature = dataset["era5_t2m_mean"][:]  # (175, 3, 3)
    lagged = dataset["era5_lag_7d"][:]       # (175, 5)，保留原列顺序
    nightlight = dataset["nightlight_features/mean"][:]

print(images.shape, labels.shape, locations.shape)
```

该示例输出 `(175, 8, 11, 11)`、`(175,)` 和 `(175, 2)`。


## 使用说明

- 不同参数文件的可选字段不完全相同，读取前可通过 `"字段名" in dataset` 检查字段是否存在。
- 同一站点同一天可能有多个图块。评估模型时建议按站点或采样事件分组划分数据，避免同一事件同时进入训练集与测试集。
- 数据包不包含预设的训练、验证和测试划分，也不包含独立的影像场景 ID、精确过境时间、采样深度或 QA 掩膜。

## 官方数据来源

| 数据组成 | 提供方 / 产品 | 官方页面 |
| --- | --- | --- |
| 水质观测 | 加拿大环境与气候变化部（ECCC），大湖水质监测资料 | [加拿大开放数据目录](https://open.canada.ca/data/en/dataset/4497ebe5-f45e-4b13-9e98-e9edd016fc66) |
| 遥感影像 | NASA Harmonized Landsat and Sentinel-2（HLS）S30 | [NASA HLS](https://hls.gsfc.nasa.gov/) |
| 气象 | ECMWF / Copernicus ERA5 系列再分析资料 | [Climate Data Store](https://cds.climate.copernicus.eu/) |
| 土地覆盖 | GlobeLand30 全球地表覆盖数据 | [GlobeLand30](https://www.globallandcover.com/) |
| 夜间灯光 | VIIRS DNB 夜间灯光产品，Earth Observation Group | [EOG 夜间灯光数据](https://eogdata.mines.edu/products/vnl/) |

本数据集包含依据[加拿大开放政府许可](https://open.canada.ca/en/open-government-licence-canada/)授权的信息（Contains information licensed under the Open Government Licence – Canada）。使用和再分发相关数据时，请遵循各数据提供方的许可与署名要求；引用数据时应注明所使用的湖泊、参数及对应数据来源。
