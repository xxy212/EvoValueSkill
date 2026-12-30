# 贵州茅台 · 研究底表

[打开交互报告](https://xxy212.github.io/EvoValueSkill/) · [回到项目](../../README.md)

研究对象为上海证券交易所 600519 普通股。按 2025-04-03 当日收盘重建，资料整理日 2026-12-30。按当时已披露资料设定情景，不把后续分配结果填回预案。制作时已知报价。只演示研究与复算，没有实际投资者立场、交易决定或事后业绩。

## 去哪里核实

| 文件 | 内容与单位 |
|---|---|
| [annual.csv](annual.csv) | 2015—2024 逐年合并营业收入、归母利润、基本 EPS、加权 ROE、经营现金、购建长期资产、客户存款和同业存放净增、归母权益、存货、酒类直销和行业产量。字段后缀标单位，金额为元，直销为万元，行业为万千升 |
| [history.csv](history.csv) | 九项年度序列共 90 个观测，金额换算成亿元保留四位小数，EPS 与 ROE 按披露精度，来源定位到 PDF 页。可直接喂给历史检查脚本 |
| [dividends.csv](dividends.csv) | 2015—2024 归属期，13 批分配与预案。年度、特别、中期及拟派分列。每笔含实施或预案公告、股数、税前金额和实际发放日，空日期表示尚未发放 |
| [peers.csv](peers.csv) | 2014—2023 同期完整的十年上市公司合并营业收入，亿元，表头为证券代码。只用来比较固定样本内部的位置 |

### 公司和行业

年报 URL 见 annual.csv 的 annual_report 列。以新浪财经财务报表库 [利润表](https://quotes.sina.cn/cn/api/openapi.php/CompanyFinanceService.getFinanceReport2022?paperCode=sh600519&source=lrb&type=4&page=1&num=20)、[资产负债表](https://quotes.sina.cn/cn/api/openapi.php/CompanyFinanceService.getFinanceReport2022?paperCode=sh600519&source=fzb&type=4&page=1&num=20) 和 [现金流量表](https://quotes.sina.cn/cn/api/openapi.php/CompanyFinanceService.getFinanceReport2022?paperCode=sh600519&source=llb&type=4&page=1&num=20) 定位数据，再在历年年报核对金额。字段依次为 BIZINCO、PARENETP、BASICEPS、PARESHARRIGH、INVE、MANANETR、ACQUASSETCASH、DEPONETR。ROE 取年报指标。2022 年归母利润与净资产采用 [2024 年报第 5 页](https://static.cninfo.com.cn/finalpage/2025-04-03/1222993920.PDF#page=5) 比较列。营业收入不含营业总收入另列的利息项目。

直销来自年报分渠道收入，2015 取 2016 比较列，2024 用酒类披露，不能与附注中全部营业收入的分拆混用。行业产量取各年行业信息，2015 取五粮液 2016 年报的上年对照。统计单位名录及往期数调整使相邻两期公布的绝对量不可直接计算可比增速，见[统计局答复](https://www.stats.gov.cn/hd/lyzx/zxgk/202405/t20240524_1954038.html)。

同行取上述利润表 BIZINCO，证券依次为 sh600519、sz000858、sz000568、sh600809、sz002304，使用披露完整的共同区间。公开数据库可能回填重述数据，未逐家逐年还原同行原始版本，不据此做历史策略回测、认定市场份额或比较组合收益。

### 重点核查与计算

- [年报第 66–68 页](https://static.cninfo.com.cn/finalpage/2025-04-03/1222993920.PDF#page=66)　经营现金增量减存款净流量同比差、再减销售商品及劳务收款增量，得到其他项目净贡献。归因是表内算术分解。母公司单独核对经营现金、投资收益收款及购建支出。
- [第 86 页](https://static.cninfo.com.cn/finalpage/2025-04-03/1222993920.PDF#page=86) 和 [第 117 页](https://static.cninfo.com.cn/finalpage/2025-04-03/1222993920.PDF#page=117)　受限准备金、不能随时支取的同业存款和现金等价物。资产重估的基础项目取第 58–61 页，余项等于总资产减单列资产。压力假设不代表成交证据。
- [第 121 页](https://static.cninfo.com.cn/finalpage/2025-04-03/1222993920.PDF#page=121)、[第 128 页](https://static.cninfo.com.cn/finalpage/2025-04-03/1222993920.PDF#page=128)、[第 136 页](https://static.cninfo.com.cn/finalpage/2025-04-03/1222993920.PDF#page=136)　非全资子公司、商标许可与基金出资义务。持股比例不直接乘合并现金。
- [分红规划](https://static.cninfo.com.cn/finalpage/2024-08-09/1220825191.PDF) 和 [2024 年度预案](https://static.cninfo.com.cn/finalpage/2025-04-03/1222993902.PDF)　每笔税前金额乘参与分配股数。特别分红计入公告标明年度，不据此判断可持续性。
- [腾讯证券历史行情](https://web.ifzq.gtimg.cn/appstock/app/fqkline/get?param=sh600519,day,2025-04-01,2025-04-09,20,)　只取 sh600519 的 day 序列在 2025-04-03 的第三列（收盘，未复权，1,568.88 元）。市值按年末已发行总股本比较，分配按预案扣除回购专户。模型公式、十年逐笔折现和反解见[试算区](https://xxy212.github.io/EvoValueSkill/#price)。预案到账时点、折现率、派现比例和未来增速都是情景假设。

## 本地复算

在仓库根目录使用 Python 3.10+。第一条命令将九组序列画到新文件，不覆盖已有文件。第二条用 CSV 刷新案例网页的内嵌数据，并生成两个发布包。正文、模型和取自附注的额外数字需要显式维护，不能换个证券代码直接套用。

```sh
python skills/evo-value-skill/scripts/history.py docs/case/history.csv --end 2024 --html history.html
python tools/build.py
```
