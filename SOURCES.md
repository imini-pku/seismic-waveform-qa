# 数据来源与处理

题图为公开地震目录和波形记录的派生图件。目录字段、人工筛选、波形处理与模拟导出错误在参考解中分别说明。仓库保留复核所需的题图和计算结果，完整原始波形请按相应档案的使用条件获取。

| 题号 | 记录线索 | 处理与用途 |
|---|---|---|
| 01 | UW 事件 [uw10573038](https://earthquake.usgs.gov/earthquakes/eventpage/uw10573038)，TTW.BHZ、ELW.HHZ、SP2.HHZ | 用拾取编号关联到时，按垂直通道截窗，去基线，保留标记并隐藏初动极性。 |
| 02 | TA.109C 的记录对 Cbd4eaa73b16ac3，样例零基行号 90、91 | 同一 40 Hz 水平波形窗，去均值后按两套方向投影。 |
| 03 | CI 事件 [ci40454583](https://earthquake.usgs.gov/earthquakes/eventpage/ci40454583)，WLA、WMD | 对照同一震源解下的 P 波走时、震中距及目录出射角。 |
| 04 | UW 事件 [uw61979466](https://earthquake.usgs.gov/earthquakes/eventpage/uw61979466)，ADEL、JAZZ、IRON、RANT、TOOM | 取 HHN 波形和震级贡献项，隐去台网震级。预测用途为题设情境。 |
| 05 | CI、UW 台网共址仪器记录及 StationXML | 校正响应、转换到地理分量、对齐时间窗，比较相对定向。另一次地震同时参与了选站，不能视作独立盲测。 |
| 06 | TA.109C 的记录对 Ce3e1100ce3202d，样例零基行号 21、94 | 两条实测水平记录经旋转得到径向波形。仅对甲的径向导出人为翻转符号，按轮次遮挡、补图。 |

## 数据归属

- 事件、震相与震级资料取自 [USGS ComCat](https://earthquake.usgs.gov/data/comcat/)。台站波形及仪器响应资料来自 [EarthScope](https://www.earthscope.org/) 与 [Southern California Earthquake Data Center](https://scedc.caltech.edu/)，涉及 CI、UW、UO 和 TA 等台网。
- 第 2、6 题使用 STEAD 与 [EQTransformer 公开样例](https://github.com/smousavi05/EQTransformer)。Mousavi, S. M., Sheng, Y., Zhu, W., & Beroza, G. C. (2019). [STanford EArthquake Dataset (STEAD): A Global Data Set of Seismic Signals for AI](https://doi.org/10.1109/ACCESS.2019.2947848). IEEE Access, 7, 179464–179476. STEAD 样例按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 标注。涉及裁窗、去均值、旋转、缩放与重新绘图。
- [复算记录](evidence/README.md) 和 [证据关系表](evidence/edges.csv) 记录第 5、6 题的计算条件、选样过程和适用范围。两题的交互图谱在评测后整理。
- 四款模型的答卷按测试时的输出存档，其中包含错误读数和待核查的推断。原答仅用于对照评分，科学判断请结合原始资料与评分依据复核。
