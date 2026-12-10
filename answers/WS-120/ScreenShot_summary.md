# ScreenShot 截图总结与辨析

> 整理范围：挂载工作区（即题中所指"桌面"目录）中的 7 张未重命名截图。
> 整理方式：逐张读图后按"内容主题—文件关联—时间线"三层归并。文中【观察到】为图中直接可见信息，【推断】为据此作出的判断，请以原图为准复核。

---

## 一、总体结论

7 张图不是零散截图，而是**两条研究线索的现场记录**，可清晰分为两批：

| 批次 | 时间 | 数量 | 性质 | 主题 |
|---|---|---|---|---|
| A 批 | 2026-01-10 20:03–21:25 | 3 张 | 自绘**图件/素材** | 一个"输入路由 → 任务分发 → 智能体范式 → 执行体"的办公/表格智能体框架架构图，含两版迭代 |
| B 批 | 2026-02-07 13:21–13:22 | 4 张 | **文献 + 环境**工作现场 | 精读 CL-bench（上下文学习基准）论文 + arXiv 论文库抓取环境 + 浏览器研究入口 |

一句话概括：**1 月在做"框架怎么画"，2 月在读"基准怎么评、语料怎么攒"。** 两批之间由"Context（上下文）"这一核心概念贯通。

---

## 二、文件清单速查表

按**真实拍摄时间**排序（注意：按文件名排序会把 `132145` 排在最前，与时间不符）。

| # | 文件名 | 时间 | 尺寸 | 类型 | 内容一句话 | 建议命名 |
|---|---|---|---|---|---|---|
| 1 | ScreenShot_2026-01-10_200308_169.png | 01-10 20:03:08 | 1600×366 | 图件素材 | PLAN→EXECUTE→DONE 三段式机器人流程横条，纯图形无图注 | `01_fig_流程条_PLAN-EXECUTE-DONE.png` |
| 2 | ScreenShot_2026-01-10_210325_653.png | 01-10 21:03:25 | 1408×1058 | 架构图 v1 | 四宫格版智能体框架：路由／任务类型／两种范式／双通路作答 | `02_fig_框架图_v1_四宫格版.png` |
| 3 | ScreenShot_2026-01-10_212541_898.png | 01-10 21:25:41 | 1310×976 | 架构图 v2 | 同一框架改为**五层命名**版：输入路由／任务分发／智能体范式／操作智能体／VLM-LLM API | `03_fig_框架图_v2_五层版.png` |
| 4 | ScreenShot_2026-02-07_132212_248.png | 02-07 13:21:12 | 3024×1648 | 环境痕迹 | Chrome 新标签页，9 个研究入口书签（含多个基准名） | `04_env_浏览器研究入口书签.png` |
| 5 | ScreenShot_2026-02-07_132218_499.png | 02-07 13:21:18 | 3024×1890 | 文献 | CL-bench 第 5 页：四大类／18 子类分类学 + 图 4 双层饼图 | `05_lit_CL-bench_p5_上下文分类学.png` |
| 6 | ScreenShot_2026-02-07_132145_115.png | 02-07 13:21:45 | 3024×1890 | 实验环境 | VS Code 远程 SSH 跑 `download_arxiv.py` 抓 cs.AI 论文（已下 3072 篇／失败 221 篇） | `06_env_VSCode_arXiv抓取_csAI.png` |
| 7 | ScreenShot_2026-02-07_132225_683.png | 02-07 13:22:25 | 3024×1890 | 文献 | CL-bench 第 1 页：标题、作者单位、摘要与图 1 定位图 | `07_lit_CL-bench_p1_标题摘要.png` |

体积分布也支持这一分组：A 批 3 张合计约 1.09 MB（矢量风绘图导出），B 批 4 张中 3 张是 3024 px 宽的全屏 Retina 截图。

---

## 三、分组详解

### 组 A｜智能体框架架构图（3 张，1 月 10 日晚）

这三张是**同一套图件系统的三个部分**，不是三份独立材料。

**A-1 `200308_169`（20:03）——组件素材条**
白底，三个圆角卡片 + 绿色箭头串联：
- **PLAN**：机器人头顶气泡（思考中），角标为"笔记本+铅笔"图标；
- **EXECUTE**：机器人举扳手，旁有积木块，角标为"扳手"圆形徽章；
- **DONE**：机器人带绿色对勾，角标为"奖杯"金色徽章。

无任何图注文字，长宽比 4.4:1，属于**徽章/流程条级的图元片段**，可直接嵌入正文做小图或插图条。

**A-2 `210325_653`（21:03）——框架图 v1（四宫格式）**
四个横向分区，从上到下：
1. **输入与路由**：Question（问号）、Table（表格）、Context（文档）三类输入 → 汇入蓝色 **RouteAgent**；
2. **任务类型**：Question Answering、Spreadsheet Manipulation、Data Visualization 三类任务，各配专属机器人插画；
3. **两种智能体范式**：
   - *Planning-Then-Execution*：PLAN → EXECUTE → DONE（线性三段，正是 A-1 的图元）；
   - *Reflection-Then-Action*：INPUT → PLAN → EXECUTE → INTERMEDIATE RESULT → FINAL RESULT，并有**从 FINAL RESULT 回连 PLAN 的弧形反馈箭头**（反思—重规划的闭环）；
4. **双通路作答**：`Q + C + T + Image → VLM → Answer`（"LLM / VLM Answer"直答通路），旁列 **Execution Agent / Code Agent**；"Planning Agent" 标注在左下，统领输入侧。

**A-3 `212541_898`（21:25）——框架图 v2（五层版）**
元素与 A-2 完全对应，但改为论文式分层标注：**INPUT & ROUTING LAYER / TASK DISTRIBUTION LAYER / AGENT PARADIGM LAYER / OPERATION AGENT LAYER / VLM / LLM API LAYER**。

两版差异（这是本次辨析的关键，说明 22 分钟内的**结构性修改意图**）：

| 维度 | v1（A-2） | v2（A-3） |
|---|---|---|
| 组织方式 | 功能块平铺 | 显式五层，可写"层"字进正文 |
| RouteAgent 图标 | 静态蓝色标签 | 换成**双向循环箭头**，强调路由的分发/回环语义 |
| 作答表达 | 并列"LLM/VLM 直答"与"Execution Agent/Code Agent"两路 | 收敛为 OPERATION AGENT 层（Planning / Execution / Code 三个并列体），直答通路不再单列 |
| API 层 | 无 | 新设 **VLM / LLM API LAYER，但框内留空** |
| 完成度 | 内容齐、像草图 | 结构齐、但底层空 → **未定稿** |

**A 组判断**：这是一篇"LLM/VLM 智能体处理表格+文档+图表问答"论文的架构图中稿，v2 是 v1 的重构版；最底层 API 层为空，说明截图时仍在补写。A-1 是被反复复用的图元（v1、v2 的第三层里都出现了这三个徽章）。

### 组 B｜文献精读与实验环境（4 张，2 月 7 日 13:21–13:22，约 73 秒内）

这 4 张是一个连续动作的切片：**开浏览器 → 翻论文 → 切到服务器跑脚本 → 回到论文首页**。

**B-1 `132225_683`（13:22:25）——CL-bench 首页**
- 《CL-bench: A Benchmark for Context Learning》，arXiv:2602.03587v1 [cs.CL]，2026 年 2 月 3 日；
- 作者：Shihan Dou、Ming Zhang、Zhangyue Yin、Chenhao Huang、Yujiong Shen、Junzhe Wang 等，单位 **Hunyuan Team, Tencent + 复旦大学**；
- 摘要要点：现有模型擅长"用预训练知识对提示做推理"，但真实任务**依赖任务特定上下文中的新知识**；作者把这种能力命名为 **context learning**，并称其区别于两类已有评测——以检索/阅读理解为主的长上下文任务，以及只学"简单任务模式"的 in-context learning；
- 规模：**500 个复杂上下文、1,899 个任务、31,607 条验证 rubric**，由领域专家撰写；
- 结果：10 个前沿模型平均仅解出 **17.2%**，最好的 **GPT-5.1 也只有 23.7%**；
- 图 1 为二维定位图：横轴 LM optimization pathway，纵轴 toward real-world complexity，左下"prompt engineering → 用预训练知识推理"，右上"context engineering → 从复杂上下文学习新知识"。

**B-2 `132218_499`（13:21:18）——CL-bench 第 5 页（p.5 / 78）**
- 正文：上下文按"人类真实遇到的场景及其学习方式"分为 **4 大类、18 子类**；
- Category 1 **Domain Knowledge Reasoning**：提供小众专业知识（虚构法律体系、新创金融工具、垂直领域知识），要求模型从上下文习得后完成判案、财务分析、专业咨询等；分 7 个子类（finance、healthcare、humanities、legal advisory、lifestyle、management、science）；
- Category 2 **Rule System Application**：提供规则明确的新形式系统（新游戏机制、数学形式化、编程语法、技术标准），分 5 个子类；
- 图 4 为双层饼图（大类环 + 子类环），子类占比：Humanities 8%、Game Mechanics 8%、Technical Standards 8%、Operational Procedures 8%、Workflow Orchestration 8%、Observational Data 7%、Finance 6%、Healthcare 6%、Science 6%、其余（Lifestyle／Management／Legal Advisory／Legal & Regulatory／Programming Syntax／Mathematical Formalism／Instructional Procedures／Simulation Environment）4%、Experimental Data 3%。四大类约为 Domain Knowledge 38%、Rule System 28%、Empirical Discovery & Simulation 18%、Procedural Task Execution 16%，分布刻意做得均衡。

**B-3 `132145_115`（13:21:45）——论文抓取现场**
- VS Code 远程 SSH 连 `10.37.113.148`，项目根为 `knowledge_cooperate`；
- 终端在 `~/knowledge_cooperate/benchmark` 执行 `python download_arxiv.py`，输出："开始下载 cs.AI 分类的论文／输出目录：arxiv_ai_papers／**已下载：3072 篇**／**失败记录：221 篇**／正在获取论文列表…"；
- 同目录 `ls` 可见：`PPTBench-Understanding`、`q2_dataset.zip`（约 4.2 GB）、`Toolathlon-Trajectories`、`Zenodo10K_old`；
- 编辑器标签：`count_context.py`、`download_arxiv.py`、`process.py`、`data.json`（当前为占位样例 `{"id":"1","job_id":"1","task":"1","answer":"1"}`）；
- 资源管理器：`make_file_env/output/` 下有 `客服`、`ai_researcher` 两个"角色"目录，`ai_researcher` 内含 **备份／图片／微信文件／文档／桌面／figures／OneDrive／temp／work** 及 `summary.json`；另有 `horse_cow/data.json`、`core.py`；
- 其他仓库：`ai_completion`、`DataSet-Gen`、`foundation_llm`、`openclaw`、`OpenManus`、`ours-tablebench-vis20`、`RAGSheetAgent`；底部有"大纲／时间线／Cue-Pro"等面板。

**B-4 `132212_248`（13:21:12）——浏览器研究入口**
- Chrome 新标签页，一排 9 个快捷入口 + 1 个"添加快捷方式"：`Context 2.0`、`GitHub`、`Restricted`、`搜索`、`Google 学术`、`Author Cons…`、`two-column…`、`weAIDB/ST-…`、`FinWorkBen…`；
- 右侧有视频通话浮窗（本机账号 `hy`，对方 `周煜赫`）。

**并联证据——两个 CL-bench 页面的标签栏**：`Context`（文件夹）、`Self-Updatable Large Lan…`、`M+: Extending MemoryLL[M]`、`MEMORYLLM: Towards S…`、`Self-Evolving LLMs via C…`、`CL-bench: A Benchmark`。

这条标签链本身信息量很大：**自更新大模型 → MemoryLLM → M+（扩展记忆）→ 自演化 LLM → CL-bench**，是一次从"记忆/参数更新"读到"上下文学习评测"的连续精读路径。

---

## 四、关联辨析：它们是怎么串起来的

**1. A-1 是 A-2、A-3 的零件，不是独立成果。**
A-2 第三层左侧、A-3 第三层左侧都嵌着同一组 PLAN/EXECUTE/DONE 徽章，尺寸、配色、机器人造型一致。A-1 应是该图元的单独导出（或放大截取），用于正文小图或封面。**归档时应放在图件目录内，而非当作独立截图。**

**2. A-2 → A-3 是同图两版，v2 仍未定稿。**
判断依据：元素集合完全一致（同样是 Q/T/C 输入、三类任务、两种范式、三个智能体角色），只换了组织语言与层级命名；且 v2 的 API 层空框、v1 的"Answer"分支消失，都指向"重画中、尚未收尾"。**两版都要留，但正文只该用 v2；v1 的价值在于保留了"VLM 直答 vs Code Agent 执行"这一设计选择的痕迹。**

**3. B-1 与 B-2 是同一份 PDF 的第 1 页与第 5 页，且阅读顺序是"先 5 后 1"。**
拍摄时间 13:21:18（p5）早于 13:22:25（p1），说明是**先看分类学结果、再回封面核对题名与作者**——典型的"先看图、后补引用信息"动作。两页页码分别为 `5 / 78` 与 `1 / 78`，同一阅读器、同一缩放条位置规律。

**4. B 批四张合起来是一件完整的事：为"上下文学习"这条线补语料与评测。**
- B-4 的书签里已有 `FinWorkBench`、`weAIDB/ST-…` 等基准入口，说明在横向比较同类基准；
- B-3 正在抓 **cs.AI 全量论文（3072 篇）**，`count_context.py`、`process.py` 与 `data.json`（含 job_id/task/answer 字段）显示这是一个"任务-答案"数据流水线；
- B-1/B-2 则是被精读的那篇基准本身。**三者构成"读基准 → 建语料 → 造任务"的闭环。**

**5. 跨批次的真正纽带是 "Context"。**
A 组架构图的第一层输入就有 **Context** 这一路；B 组精读的核心概念正是 **context learning**（模型必须从任务上下文里学新知识）。【推断】1 月的框架设计与 2 月的基准阅读服务于同一条论证：*现有智能体/模型对"任务特定上下文"的利用不足，因此既需要框架侧的 Context 通路，也需要评测侧的 CL-bench 来量化差距。*

**6. B-3 的目录结构暴露了"合成办公桌面"这条暗线。**
`make_file_env/output/ai_researcher/` 下的 **桌面、文档、图片、微信文件、OneDrive、备份、temp**，加上 `客服` 角色目录和 `summary.json`，是典型的"**虚构一个用户、铺一套假文件环境、让智能体在里面干活**"的构造方式；配合 `PPTBench-Understanding`、`Toolathlon-Trajectories`、`ours-tablebench-vis20`、`RAGSheetAgent` 等仓库名，可见研究对象是**表格/文档/幻灯片类办公任务的智能体**。【推断】A 组架构图里的 "Spreadsheet Manipulation"、"Data Visualization" 与此完全对位——框架、环境、基准是同一条研究链的三段。

**7. B-4 是弱信息但有定位价值。**
无正文，仅书签与通话浮窗；它的作用是**证明这批文献阅读发生在哪套浏览器工作区里**（Google 学术 + GitHub + 双栏排版工具 + 作者贡献声明页），属于"环境上下文"，归档时不必与论文页混放。

---

## 五、时间线还原

```
2026-01-10  20:03  导出 PLAN/EXECUTE/DONE 图元条（A-1）
            21:03  框架图 v1 四宫格版成形（A-2）
            21:25  改为五层命名版 v2，API 层留空（A-3）      ← 图件迭代，22 分钟内完成重构
2026-02-07  13:21:12  打开浏览器研究入口（B-4）
            13:21:18  读 CL-bench 第 5 页分类学与饼图（B-2）
            13:21:45  切到服务器跑 download_arxiv.py，已下 3072 篇（B-3）
            13:22:25  回读 CL-bench 第 1 页题目/作者/摘要（B-1）
```

两批相隔近一个月：**1 月 10 日是"画框架"的深夜（20:03–21:25），2 月 7 日是"读基准 + 备语料"的午后（13:21–13:22，73 秒内四次操作）。**

---

## 六、缺口与不确定项

- **A 组缺图注与正文**：无法确认这套框架是自研系统还是对某开源方案的复现；`RouteAgent`、`Execution Agent`、`Code Agent` 是自命名还是沿用文献术语，图中无出处标注，**引用前须核对**。
- **A-3 的 API 层为空**，v2 不能直接当定稿图用，否则会带着空框进入正文。
- **CL-bench 只截到第 1、5 页**，第 2–4 页（方法与数据构造）与第 6 页之后（实验与结论）缺失，无法据此复述完整方法。
- **B-3 只见运行日志，未见脚本与数据**：`summary.json` 内容、221 篇失败原因、`q2_dataset.zip` 的用途均不可知。
- **7 张图全部缺少"这份截图是为了什么"的线索**（无批注、无标注箭头、无待办文字），以上分组依据的是画面内容与标签栏，属**结构性证据**而非作者明示。

---

## 七、建议的归档方式

**目录建议**（把两类彻底分开，避免以后再混）：

```
research/
├── figures/
│   ├── 01_fig_流程条_PLAN-EXECUTE-DONE.png
│   ├── 02_fig_框架图_v1_四宫格版.png
│   └── 03_fig_框架图_v2_五层版.png
├── literature/
│   ├── 05_lit_CL-bench_p5_上下文分类学.png
│   └── 07_lit_CL-bench_p1_标题摘要.png
└── env/
    ├── 04_env_浏览器研究入口书签.png
    └── 06_env_VSCode_arXiv抓取_csAI.png
```

**命名规则**：`序号_类型_主题_细节`，其中类型固定为 `fig`（自绘图件）/ `lit`（文献页）/ `env`（环境痕迹）。这样文件名排序即时间/主题排序，原始时间戳（`2026-01-10_200308`）建议一并保留在文件属性或清单里，别丢。

**优先处理三件事**：
1. 把 A-3 的 VLM/LLM API 层补完并定稿，同时归档 v1 备查；
2. 补 CL-bench 第 2–4 页截图，凑齐方法部分；
3. 给 B-3 的抓取任务留一份结果快照（成功 3072 / 失败 221 及失败清单），否则这条实验无法复现。
