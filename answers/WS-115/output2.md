# 下载文件夹论文整理：重复论文清单

> 处理对象：本次工作区中的“下载”文件夹（`/workspace/work`，其中共 17 个 PDF）
>
> 判定方式：逐文件计算 SHA-256 + 读取 PDF 内嵌元数据（标题/作者/页数）+ 抽取正文做文本指纹比对，不只依赖文件名
>
> 记录文件：`output2.md`（即本文件，已放在同一文件夹内）

## 一、结论

| 项目 | 数量 |
| --- | --- |
| 文件夹内 PDF 总数 | 17 |
| 不同论文总数 | 14 |
| 重复组 | 2 组 |
| 涉及重复的文件 | 5 个（其中 3 个是多余副本） |
| 可清理的多余副本 | 3 个，合计约 10.8 MB |
| 同一论文不同版本（v1/v2 等）并存 | 0 组 |

要点：

1. 重复都属于“同一个 PDF 被下载/另存了多次”，副本与主文件字节完全一致（SHA-256 相同），不是同题不同版本的论文。
2. **SPRInG**（arXiv 2601.09974v1）被存了 **3 份**，可删 2 份（每份 1.43 MB）；**Proc3D**（arXiv 2601.12234v1）被存了 **2 份**，可删 1 份（7.96 MB）。清理全部 3 个副本可省约 10.8 MB。
3. 其余 12 篇论文各只有 1 个文件，内容互不相同；也没有出现“同一篇论文同时下了 v1 和 v2”的情况，不需要按版本取舍。
4. 我只做了识别与记录，**没有删除任何文件**；如需清理，按第五节的命令执行（每篇保留 1 份）。

## 二、重复明细

### 重复组 1：SPRInG — 3 份同一文件

- 标题：**SPRInG: Continual LLM Personalization via Selective Parametric Adaptation and Retrieval-Interpolated Generation**
- 作者：Seoyeon Kim、Jaehyung Kim
- arXiv：2601.09974v1　页数：23　单份大小：1.43 MB　三份内容完全相同

| 文件 | 大小 | SHA-256（前 16 位） | 处理建议 |
| --- | --- | --- | --- |
| `2601.09974v1.pdf` | 1.43 MB | `2fb4e69405425c6c` | **保留**（原始下载名） |
| `2601.09974v1 (1).pdf` | 1.43 MB | `2fb4e69405425c6c` | 可删除（与主文件完全重复） |
| `2601.09974v1 (2).pdf` | 1.43 MB | `2fb4e69405425c6c` | 可删除（与主文件完全重复） |

### 重复组 2：Proc3D — 2 份同一文件

- 标题：**Proc3D: Procedural 3D Generation and Parametric Editing of 3D Shapes with Large Language Models**
- 作者：Fadlullah Raji、Stefano Petrangeli、Matheus Gadelha 等（共 6 人）
- arXiv：2601.12234v1　页数：21　单份大小：7.96 MB　两份内容完全相同

| 文件 | 大小 | SHA-256（前 16 位） | 处理建议 |
| --- | --- | --- | --- |
| `2601.12234v1.pdf` | 7.96 MB | `c756075753d2d8e5` | **保留**（原始下载名） |
| `2601.12234v1 (1).pdf` | 7.96 MB | `c756075753d2d8e5` | 可删除（与主文件完全重复） |

## 三、判定依据

`(1)`、`(2)` 这类后缀既可能来自重复下载，也可能来自“同一篇论文的另一版”，所以做了三层核对：

| 层级 | 做法 | 结果 |
| --- | --- | --- |
| 字节级 | 计算 17 个文件的 SHA-256 并分组 | 仅 2 组哈希相同：09974（3 个文件）、12234（2 个文件）；其余 12 个哈希两两不同 |
| 文本级 | `pdftotext` 抽取每个 PDF 的前两页，按 8 词滑动窗口生成指纹，两两算 Jaccard 相似度 | 上述两组组内为 1.000；其余任意两个不同论文之间相似度均为 0.000，说明没有“改了文件名但内容相同”的隐蔽重复 |
| 元数据级 | 比对 PDF 内嵌标题 / 作者 / 页数 | 两组组内三项完全一致；14 篇论文标题互不相同 |

结论：这份文件夹的“重复”只是**同一文件存了多份**，不存在“同一篇论文的不同版本”需要保留比对（2512.21898 只有 v2、2601.11969 只有 v2，均无对应 v1），每篇保留一份即可。

## 四、去重后应保留的 14 篇论文

| # | 保留文件 | 标题 | 作者 | 页数 | 方向 |
| --- | --- | --- | --- | --- | --- |
| 1 | `2512.21898v2.pdf` | Flexible Multitask Learning with Factorized Diffusion Policy | Chaoqi Liu、Haonan Chen、Sigmund H. Høeg 等（共 7 人） | 10 | 机器人多任务学习 / 扩散策略 |
| 2 | `2601.09974v1.pdf` | SPRInG: Continual LLM Personalization via Selective Parametric Adaptation and Retrieval-Interpolated Generation | Seoyeon Kim、Jaehyung Kim | 23 | LLM 持续个性化 / 参数适配 + 检索 |
| 3 | `2601.10349v1.pdf` | SuS: Strategy-aware Surprise for Intrinsic Exploration | Mark Kashirskiy、Ilya Makarov | 8 | 强化学习内在探索 |
| 4 | `2601.10651v1.pdf` | Multi-Property Synthesis | Christoph Weinhuber、Yannik Schnitzer、Alessandro Abate 等（共 6 人） | 12 | 形式化方法 / 多属性 LTLf 合成 |
| 5 | `2601.11147v1.pdf` | Do We Always Need Query-Level Workflows? Rethinking Agentic Workflow Generation for Multi-Agent Systems | Zixu Wang、Bingbing Xu、Yige Yuan 等（共 5 人） | 17 | LLM 多智能体工作流生成 |
| 6 | `2601.11421v1.pdf` | The Great March 100: 100 Detail-oriented Tasks for Evaluating Embodied AI Agents | Ziyu Wang、Chenyuan Liu、Yushun Xiang 等（共 19 人） | 13 | 具身智能体评测基准 |
| 7 | `2601.11969v2.pdf` | MemoryRewardBench: Benchmarking Reward Models for Long-Term Memory Management in Large Language Models | Zecheng Tang、Baibei Ji、Ruoxi Sun 等（共 10 人） | 29 | LLM 长期记忆 / 奖励模型基准 |
| 8 | `2601.12049v1.pdf` | FocaLogic: Logic-Based Interpretation of Visual Model Decisions | Chenchen Zhao、Muxi Chen、Qiang Xu | 12 | 视觉模型可解释性（逻辑表示） |
| 9 | `2601.12099v1.pdf` | Large language models struggle with ethnographic text annotation | Leonardo S. Goodall、Dor Shilton、Daniel A. Mullins、Harvey Whitehouse | 27 | LLM 用于民族志文本标注 |
| 10 | `2601.12141v1.pdf` | TIDE: A Trace-Informed Depth-First Exploration for Planning with Temporally Extended Goals | Yuliia Suprun、Khen Elimelech、Lydia E. Kavraki、Moshe Y. Vardi | 63 | 时序扩展目标任务规划 |
| 11 | `2601.12234v1.pdf` | Proc3D: Procedural 3D Generation and Parametric Editing of 3D Shapes with Large Language Models | Fadlullah Raji、Stefano Petrangeli、Matheus Gadelha 等（共 6 人） | 21 | 3D 生成与参数化编辑 |
| 12 | `2601.12667v1.pdf` | Empowering All-in-Loop Health Management of Spacecraft Power System in the Mega-Constellation Era via Human-AI Collaboration | Yi Di、Zhibin Zhao、Fujin Wang 等（共 8 人） | 34 | 航天器电源系统健康管理 / 人机协作 |
| 13 | `2601.12904v1.pdf` | From Prefix Cache to Fusion RAG Cache: Accelerating LLM Inference in Retrieval-Augmented Generation | Jiahao Wang、Weiyu Xie、Mingxing Zhang 等（共 13 人） | 28 | RAG 推理加速 / 前缀缓存融合 |
| 14 | `2601.12951v1.pdf` | Beyond Accuracy: Characterizing Code Comprehension Capabilities in (Large) Language Models | Felix Mächtle、Jan-Niclas Serr、Nils Loose、Thomas Eisenbarth | 5 | 代码理解能力评测 |

## 五、清理建议（本次未执行删除）

若要腾出空间，删除下面 3 个多余副本即可，保留同名主文件；删除后文件夹为 14 个 PDF，一篇一份：

```bash
cd "/workspace/work"
rm -- "2601.09974v1 (1).pdf"
rm -- "2601.09974v1 (2).pdf"
rm -- "2601.12234v1 (1).pdf"
```

这些副本与主文件字节一致，删除不会丢失任何内容；但删除不可恢复，所以本次只做记录、未实际动手。需要我执行清理，或改成“移到 `_duplicates/` 子文件夹”这种可回退的方式，告诉我即可。

## 六、附：全部文件清点

| 文件 | 大小 | 页数 | SHA-256（前 16 位） | 状态 |
| --- | --- | --- | --- | --- |
| `2512.21898v2.pdf` | 8.77 MB | 10 | `4d55a9a5ad5d429b` | 保留 |
| `2601.09974v1 (1).pdf` | 1.43 MB | 23 | `2fb4e69405425c6c` | 重复副本（可删） |
| `2601.09974v1 (2).pdf` | 1.43 MB | 23 | `2fb4e69405425c6c` | 重复副本（可删） |
| `2601.09974v1.pdf` | 1.43 MB | 23 | `2fb4e69405425c6c` | 保留 |
| `2601.10349v1.pdf` | 379 KB | 8 | `a58ccd58d76c162d` | 保留 |
| `2601.10651v1.pdf` | 529 KB | 12 | `61494f62324fdec4` | 保留 |
| `2601.11147v1.pdf` | 5.16 MB | 17 | `4394aba76aa12493` | 保留 |
| `2601.11421v1.pdf` | 4.29 MB | 13 | `cf489e92b48d567d` | 保留 |
| `2601.11969v2.pdf` | 1.26 MB | 29 | `dcad73f1f174b991` | 保留 |
| `2601.12049v1.pdf` | 2.27 MB | 12 | `fd9376ab1e995350` | 保留 |
| `2601.12099v1.pdf` | 1.17 MB | 27 | `55a7cff1c9538fe8` | 保留 |
| `2601.12141v1.pdf` | 1.25 MB | 63 | `4ac847aca5fb961f` | 保留 |
| `2601.12234v1 (1).pdf` | 7.96 MB | 21 | `c756075753d2d8e5` | 重复副本（可删） |
| `2601.12234v1.pdf` | 7.96 MB | 21 | `c756075753d2d8e5` | 保留 |
| `2601.12667v1.pdf` | 3.70 MB | 34 | `05e6b235bf86f078` | 保留 |
| `2601.12904v1.pdf` | 2.56 MB | 28 | `2384b05a2bdfe9e3` | 保留 |
| `2601.12951v1.pdf` | 458 KB | 5 | `668925b8fcc8a479` | 保留 |

合计 17 个文件，约 52.0 MB；去重后 14 个，约 41.2 MB，可释放约 10.8 MB。
