# WorkBuddy Bench v1.0 · Office / Web / Code

[逐题索引（200 题）](tasks.csv)列出上游任务 ID、可在 GitHub 浏览的题面、题包内路径，以及与原 400 题重合的本地题号。下列下载是完整的腾讯原包，含任务定义、运行环境与上游评分材料。

| 子集 | 题数 | 原批次已收录 | 本次新增 | 完整题包 |
|---|---:|---:|---:|---|
| [Office](office/) | 50 | 40 | 10 | [下载 Office](https://github.com/sorayatttong/officebench-eval/releases/download/workbuddy-v1.0/wb-bench-office-v1.0.tar.gz) |
| [Web](web/) | 70 | 0 | 70 | [下载 Web](https://github.com/sorayatttong/officebench-eval/releases/download/workbuddy-v1.0/wb-bench-web-v1.0.tar.gz) |
| [Code](code/) | 80 | 0 | 80 | [下载 Code](https://github.com/sorayatttong/officebench-eval/releases/download/workbuddy-v1.0/wb-bench-code-v1.0.tar.gz) |

**使用方式：** 将三个原包下载到同一目录，放入本目录的 [SHA256SUMS](SHA256SUMS)，运行 `shasum -a 256 -c SHA256SUMS` 核验。按[官方评测框架说明](https://github.com/Tencent/workbuddy-bench/tree/1bcd5f6de61504e2684073a0b79bbb4ffe4dbdac)解压外层题包到框架的 `datasets/`，保留内层工作区压缩包给容器使用。正式评测时使用官方框架隔离被测智能体与评分材料。

**版本与权利：** [腾讯官方数据快照](https://huggingface.co/datasets/tencent/workbuddy-bench/tree/f34cb221db1383f6f1e292af7aec882a2b5e16e3)，Copyright (C) 2026 Tencent。三个原包和单列的题面均原样保留；索引与题号映射由本仓库整理。使用与再分发请参阅[腾讯许可证](LICENSE)和原包内第三方声明。
