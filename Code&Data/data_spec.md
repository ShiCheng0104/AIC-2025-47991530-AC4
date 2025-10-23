# 数据文件规范

一、总体规则

1. 所有 CSV 文件必须包含 `csvTime` 字段，且时间格式应可被 pandas 解析，建议格式："YYYY-MM-DD HH:MM:SS"（秒可选）。
2. 每个采集设备/子系统应至少提供一份 CSV 文件；若存在多路（如 `Port1_ksbg_1.csv`, `Port1_ksbg_2.csv`）但字段有重合或冗余，可合并为单一文件，或保留最少一份满足前端与脚本所需字段的 CSV。
3. 文件命名规范：

- `Ajia_plc_1.csv`（A架）
  - 用途：A架开关机/电流/角度检测、分段、LLM 预测等；脚本 `data_process.py` 明确读取并最终输出 `A架动作表.csv`。
  - 必填字段（至少）：`csvTime`, `Ajia-0_v`, `Ajia-3_v`, `Ajia-5_v`。
- `device_13_11_meter_1311.csv`（折臂吊车）
  - 用途：折臂吊车关键动作判定，脚本对字段 `13-11-6_v` 有大量处理逻辑。
  - 必填字段：`csvTime`, `13-11-6_v`。
- `Port3_ksbg_9.csv`（艏侧推系统 DP）
  - 用途：判定 ON DP / OFF DP，脚本直接读取 `P3_33` 字段并标注。
  - 必填字段：`csvTime`, `P3_33`。
- 一号推进/推进器/舵桨/发电机相关 CSV（前端与脚本均使用）：
  - `Port1_ksbg_1.csv`, `Port1_ksbg_2.csv`, `Port1_ksbg_3.csv`, `Port1_ksbg_4.csv`, `Port1_ksbg_5.csv`
    - 用途：发电机/艏推等参数（如 P1_2,P1_3,P1_66,P1_80,P1_88.14,P1_90.5 等）。脚本 `dynamo_run_map` 使用 `Port1_ksbg_3.csv`/`Port1_ksbg_4.csv`。
    - 必填字段：`csvTime`, P1_*（第1台/第2台/第3台发电机相关字段），至少确保 `P1_88.14` 在 `Port1_ksbg_3.csv`、`P1_90.5` 在 `Port1_ksbg_4.csv`（用于标注运行状态）。
  - `Port2_ksbg_1.csv` ... `Port2_ksbg_4.csv`：同理，用于三号柴油发电机与其他监控字段（`P2_73.8`, `P2_74.15` 在 `Port2_ksbg_3.csv`）。
- `Jiaoche_plc_1.csv`（绞车/放缆）
  - 用途：放缆收缆标注。
  - 必填字段：`csvTime` 以及绞车相关 PLC_point* 字段或特定命名字段。

- `device_1_2_meter_102.csv`, `device_1_3_meter_103.csv`, `device_1_5_meter_105.csv`, `device_1_15_meter_115.csv`
  - 这些通常属于绞车/变频器/舵桨等设备的不同表；如果数据采集系统按端口拆分，多路数据可合并到同一设备文件。推荐至少保留一个包含关键字段（比如 1-15-6_v, 1-15-10_v）的文件用于前端显示与报警。
- `device_13_2_meter_1302.csv`, `device_13_3_meter_1303.csv`, `device_13_14_meter_1314.csv`（二号门架/二号液压泵等）
  - 推荐保留关键参数字段（如 13-14-6_v, 13-14-10_v）。
- `Port3_ksbg_8.csv`, `Port3_ksbg_10.csv`, `Port4_ksbg_7.csv`, `Port4_ksbg_8.csv`, `Port4_ksbg_9.csv`
  - 用于推进器/艏推的不同参数（前端列出）。如果仅需要艏侧推 DP 检测，`Port3_ksbg_9.csv` 为关键，其余可根据需要保留。

4. 数据文件位置：在确认数据文件满足规范后，将数据文件导入devlop_data，并修改对应config来完成数据读取和处理。详见README文件。

二、其余建议

1. 单设备优先1个 CSV：若同一设备存在 `*_1.csv`, `*_2.csv`, `*_3.csv`，原则上仅需保留一份包含关键字段的 CSV（例如发电机若多个文件分散字段，则合并为 `Port1_ksbg.csv` 或至少保留 `Port1_ksbg_3.csv`/`Port1_ksbg_4.csv` 以满足依赖）。

2. 建议检查动作和规则对照表以确认数据映射的设备动作是否在新上传的数据上依旧生效,并建议调整设备参数详情表来完善设备状态和报警阈值相关规则。

三、字段释义

说明：以下为本规范中出现的字段释义条目，并附上字段单位。

- csvTime
  - 名称：时间
  - 来源：所有数据表通用
  - 单位：无
  - 说明：记录采样时间；后端以秒或分钟粒度读取，前端按分钟聚合。

- Ajia-0_v（A架右舷角度）
  - 来源：Ajia_plc_1.csv
  - 单位：°

- Ajia-3_v（1启动柜电流）
  - 来源：Ajia_plc_1.csv
  - 单位：A

- Ajia-5_v（2启动柜电流）
  - 来源：Ajia_plc_1.csv
  - 单位：A

- 13-11-6_v（折臂吊车液压-有功功率）
  - 来源：device_13_11_meter_1311.csv
  - 单位：kW

- P3_33（用于 DP ON/OFF 判定的信号量）
  - 来源：Port3_ksbg_9.csv
  - 单位：按字段释义.csv标注为 kW（实际在脚本中作为状态量使用，判断 0 与 >0 的切换）

- P1_88.14（1号柴油发电机 固定转速状态/信号）
  - 来源：Port1_ksbg_3.csv
  - 单位：阈值/状态（脚本中以 ==1 判定运行）

- P1_90.5（2号柴油发电机 固定转速状态/信号）
  - 来源：Port1_ksbg_4.csv
  - 单位：阈值/状态（脚本中以 ==1 判定运行）

- P2_73.8（3号柴油发电机 固定转速状态/信号）
  - 来源：Port2_ksbg_3.csv
  - 单位：阈值/状态

- P2_74.15（4号柴油发电机 固定转速状态/信号）
  - 来源：Port2_ksbg_3.csv
  - 单位：阈值/状态

- P1_2（1号柴油发电机 转速）
  - 来源：Port1_ksbg_1.csv
  - 单位：RPM

- P1_3（1号柴油发电机 燃油消耗率）
  - 来源：Port1_ksbg_1.csv
  - 单位：L/h

- P1_66（1号柴油发电机 有功功率）
  - 来源：Port1_ksbg_3.csv
  - 单位：kW

- P1_80（艏推 主开关电流）
  - 来源：Port1_ksbg_4.csv
  - 单位：A

- P2_2（3号柴油发电机 转速）
  - 来源：Port2_ksbg_1.csv
  - 单位：RPM

- P2_3（3号柴油发电机 燃油消耗率）
  - 来源：Port2_ksbg_1.csv
  - 单位：L/h

- P2_51（3号柴油发电机 有功功率）
  - 来源：Port2_ksbg_2.csv
  - 单位：kW

- P3_15（1号推进变频器 功率反馈）
  - 来源：Port3_ksbg_8.csv
  - 单位：kW

- P3_32（1号推进变频器 功率允许）
  - 来源：Port3_ksbg_8.csv
  - 单位：kW

- P4_15（二号推进变频器 功率允许）
  - 来源：Port4_ksbg_7.csv
  - 单位：kW

- P4_16（二号推进变频器 功率反馈）
  - 来源：Port4_ksbg_7.csv
  - 单位：kW

- 1-15-6_v（绞车变频器 有功功率）
  - 来源：device_1_15_meter_115.csv
  - 单位：kW

- 1-15-10_v（绞车变频器 频率）
  - 来源：device_1_15_meter_115.csv
  - 单位：Hz（字段释义.csv中为缩放值/100）

- 13-14-6_v（二号门架主液压泵 有功功率）
  - 来源：device_13_14_meter_1314.csv
  - 单位：kW

- 13-14-10_v（二号门架主液压泵 频率）
  - 来源：device_13_14_meter_1314.csv
  - 单位：Hz（字段释义.csv中为缩放值/100）

- PLC_point0_value（绞车A放缆长度）
  - 来源：Jiaoche_plc_1.csv
  - 单位：m

- PLC_point1_value（绞车A放缆速度）
  - 来源：Jiaoche_plc_1.csv
  - 单位：m/s

- PLC_point2_value（绞车A张力）
  - 来源：Jiaoche_plc_1.csv
  - 单位：kN

- PLC_point3_value（绞车B放缆长度）
  - 来源：Jiaoche_plc_1.csv
  - 单位：m

- PLC_point4_value（绞车B放缆速度）
  - 来源：Jiaoche_plc_1.csv
  - 单位：m/s

- PLC_point5_value（绞车B张力）
  - 来源：Jiaoche_plc_1.csv
  - 单位：kN

四、按 CSV 分组的字段释义（核心字段）

1) Ajia_plc_1.csv（A架）

- csvTime：时间（无单位）
- Ajia-0_v：A架右舷角度（°）
- Ajia-1_v：A架左舷角度（°）
- Ajia-2_v：1启动柜电压（V）
- Ajia-3_v：1启动柜电流（A）
- Ajia-4_v：2启动柜电压（V）
- Ajia-5_v：2启动柜电流（A）

2) device_1_2_meter_102.csv（一号舵桨转舵A）

- csvTime：时间
- 1-2-0_v：Ua电压（V，原始值/10）
- 1-2-6_v：有功功率（kW）
备注：其它 1-2-1_v/…/1-2-13_v 对应 Ub/Uc、电流、功率因数、频率等，见字段释义.csv。

3) device_1_3_meter_103.csv（一号舵桨转舵B）

- csvTime：时间
- 1-3-0_v：Ua电压（V，原始值/10）
- 1-3-6_v：有功功率（kW）

4) device_1_5_meter_105.csv（一号门架主液压泵）

- csvTime：时间
- 1-5-0_v：Ua电压（V，原始值/10）
- 1-5-6_v：有功功率（kW）
- 1-5-10_v：频率（Hz，原始值/100）

5) device_1_15_meter_115.csv（绞车变频器）

- csvTime：时间
- 1-15-0_v：Ua电压（V，原始值/10）
- 1-15-6_v：有功功率（kW）
- 1-15-10_v：频率（Hz，原始值/100）

6) device_13_2_meter_1302.csv（舵桨A-另一组）

- csvTime：时间
- 13-2-0_v：Ua电压（V，原始值/10）
- 13-2-6_v：有功功率（kW）

7) device_13_3_meter_1303.csv（舵桨B-另一组）

- csvTime：时间
- 13-3-0_v：Ua电压（V，原始值/10）
- 13-3-6_v：有功功率（kW）

8) device_13_11_meter_1311.csv（折臂吊车液压）

- csvTime：时间
- 13-11-0_v：Ua电压（V，原始值/10）
- 13-11-6_v：有功功率（kW）

9) device_13_14_meter_1314.csv（二号门架主液压泵）

- csvTime：时间
- 13-14-0_v：Ua电压（V，原始值/10）
- 13-14-6_v：有功功率（kW）
- 13-14-10_v：频率（Hz，原始值/100）

10) Jiaoche_plc_1.csv（绞车PLC）

- csvTime：时间
- PLC_point0_value：绞车A放缆长度（m）
- PLC_point1_value：绞车A放缆速度（m/s）
- PLC_point2_value：绞车A张力（kN）
- PLC_point3_value：绞车B放缆长度（m）
- PLC_point4_value：绞车B放缆速度（m/s）
- PLC_point5_value：绞车B张力（kN）

11) Port1_ksbg_1.csv（一号发电机-基础）

- csvTime：时间
- P1_2：转速（RPM）
- P1_3：燃油消耗率（L/h）
- P1_24：二号发电机转速（RPM）
- P1_25：二号发电机燃油消耗率（L/h）

12) Port1_ksbg_2.csv（停泊/应急机）

- csvTime：时间
- P1_46：转速（RPM）
- P1_47：燃油消耗率（L/h）

13) Port1_ksbg_3.csv（一号发电机-功率/状态）

- csvTime：时间
- P1_66：有功功率（kW）
- P1_75：有功功率（kW，另一机组）
- P1_88.14：固定转速状态（阈值/状态）

14) Port1_ksbg_4.csv（艏推主开关/二号发电机状态）

- csvTime：时间
- P1_80：主开关电流（A）
- P1_90.5：固定转速状态（阈值/状态）

15) Port1_ksbg_5.csv（主开关电流-另一路）

- csvTime：时间
- P1_81：主开关电流（A）

16) Port2_ksbg_1.csv（三号发电机-基础）

- csvTime：时间
- P2_2：转速（RPM）
- P2_3：燃油消耗率（L/h）
- P2_24：转速（RPM）
- P2_25：燃油消耗率（L/h）

17) Port2_ksbg_2.csv（三号发电机-功率）

- csvTime：时间
- P2_51：有功功率（kW）

18) Port2_ksbg_3.csv（三/四号发电机-状态）

- csvTime：时间
- P2_60：有功功率（kW）（如存在）
- P2_73.8：固定转速状态（阈值/状态）
- P2_74.15：固定转速状态（阈值/状态）

19) Port2_ksbg_4.csv（三/四号发电机-电流）

- csvTime：时间
- P2_63：主开关电流（A）
- P2_64：主开关电流（A）

20) Port3_ksbg_8.csv（一号推进变频器）

- csvTime：时间
- P3_15：功率反馈（kW）
- P3_32：功率允许（kW）

21) Port3_ksbg_9.csv（艏推/DP相关）

- csvTime：时间
- P3_16：方位命令百分比（%）
- P3_17：方位反馈百分比（%）
- P3_18：功率反馈（kW）
- P3_33：功率允许/DP状态量（脚本按 0/非0 判定）（kW）

22) Port3_ksbg_10.csv（一号舵桨控制）

- csvTime：时间
- P3_19：方位命令（%）
- P3_20：方位反馈（%）
- P3_21：转速命令（RPM）
- P3_22：转速反馈（RPM）

23) Port4_ksbg_7.csv（二号推进变频器）

- csvTime：时间
- P4_15：功率允许（kW）
- P4_16：功率反馈（kW）

24) Port4_ksbg_8.csv（二号舵桨控制-部分）

- csvTime：时间
- P4_17：方位命令（%）
- P4_18：方位反馈（%）
- P4_19：控制/方位参数（%）
- P4_20：控制/方位参数（%）
- P4_21：功率反馈（kW）
- P4_22：功率允许（kW）

25) Port4_ksbg_9.csv（二号舵桨控制-另一组）

- csvTime：时间
- P4_23：方位命令（%）
- P4_24：方位反馈（%）
- P4_25：转速命令（RPM）
- P4_26：转速反馈（RPM）

备注：若某些字段在实际数据中缺失或命名存在差异，请以 `devlop_data/assets/init_data` 中的样例 CSV 与 `字段释义.csv` 为准，并在接入前通过 `data_validator.py` 做最小校验。
