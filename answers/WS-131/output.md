# ST-Raptor 项目文件备份说明

## 一、本次操作

在项目根目录 `project/ST-Raptor/` 下新建 `backup/` 子文件夹，将当前目录中的全部 6 个 `.py` 文件完整复制到其中，作为后续进一步优化改进前的代码快照。

- 操作方式：**复制**，不是移动。原文件全部保留在原位置，路径、内容、修改时间均未变动。
- 备份范围：项目根目录下的 6 个顶层 `.py` 文件（本工作区可见的全部 Python 源文件）。
- 未做改动：没有修改、重命名或删除任何原始文件，也没有改动任何非 `.py` 文件。

## 二、文件结构变化

变更前：

```
ST-Raptor/
├── ai_evaluate.py
├── clean_cache.py
├── embedding.py
├── gradio_app.py
├── main.py
└── table_preprocess.py
```

变更后：

```
ST-Raptor/
├── ai_evaluate.py
├── clean_cache.py
├── embedding.py
├── gradio_app.py
├── main.py
├── table_preprocess.py
├── backup/                 # 新增：代码备份目录
│   ├── ai_evaluate.py
│   ├── clean_cache.py
│   ├── embedding.py
│   ├── gradio_app.py
│   ├── main.py
│   └── table_preprocess.py
└── output.md               # 新增：本说明文件
```

结构变化的实质只有两点：新增一个 `backup/` 目录（一级子目录），新增一份 `output.md` 说明文档。`backup/` 内部保持扁平结构，与项目根目录的层级完全一致，便于对照和整体回滚。

## 三、备份文件清单

| 备份文件 | 行数 | 大小 (字节) | 文件职责 |
| --- | ---: | ---: | --- |
| `backup/main.py` | 214 | 8,232 | 查询问答主流程：`answer_question`、`benchmark`、`main`，串联表格解析、树构建与查询管线 |
| `backup/gradio_app.py` | 341 | 11,578 | Gradio 交互界面：`create_interface`、`answer_question`、`process_table_for_tree`、缓存清理等 |
| `backup/table_preprocess.py` | 367 | 12,628 | 表格预处理：`excel2tree`、`process_excel_files`、`process_pkl_files` 及多进程批量处理入口 |
| `backup/embedding.py` | 535 | 20,187 | 向量化与相似度检索：`EmbeddingModel` 类、`calculate_topk_similarity`、子表匹配等 |
| `backup/ai_evaluate.py` | 157 | 4,367 | 评测指标：METEOR / ROUGE / BLEU 计算与批量评测流程 `evaluate` |
| `backup/clean_cache.py` | 39 | 1,136 | 缓存目录清理工具 `clear_cache_folder` 及其命令行入口 |

合计 6 个文件、1,653 行、约 58 KB。

## 四、脚本间依赖关系

备份目录只是快照，不改变原有导入关系。各文件对项目内其他模块的依赖如下：

- `main.py`、`gradio_app.py` → `query.primitive_pipeline`、`table2tree.extract_excel`、`table2tree.feature_tree`、`utils.constants`
- `table_preprocess.py` → `clean_cache.clear_cache_folder`、`embedding`（`from embedding import *`）、`table2tree.feature_tree`
- `embedding.py` → `utils.constants`、`utils.api_utils.embedding_generate`、`table2tree.feature_tree`
- `ai_evaluate.py` → `utils.api_utils`、`utils.prompt_template`、`utils.constants`
- `clean_cache.py` → `utils.constants`

需要注意：`table_preprocess.py` 与本目录内的 `clean_cache.py`、`embedding.py` 是同级直接导入关系。`backup/` 内的副本如果被单独执行，仍需依赖项目其余目录（`utils/`、`query/`、`table2tree/`）以及同级的其他模块才能运行。因此建议把 `backup/` 当作只读快照，日常运行仍以根目录下的文件为准。

## 五、备份完整性校验

复制后逐文件做了 SHA-256 比对，6 个备份文件与原文件哈希全部一致，且原文件未被改动：

| 文件 | 校验结果 |
| --- | --- |
| `ai_evaluate.py` | 哈希一致 |
| `clean_cache.py` | 哈希一致 |
| `embedding.py` | 哈希一致 |
| `gradio_app.py` | 哈希一致 |
| `main.py` | 哈希一致 |
| `table_preprocess.py` | 哈希一致 |

同时确认：根目录 `.py` 文件 6 个，`backup/` 内 `.py` 文件 6 个，数量对应无遗漏；复制时使用了保留时间戳的方式，备份文件与原文件的修改时间相同，便于日后判断备份时点。

## 六、后续使用建议

1. 优化改动请在根目录的原文件上进行，`backup/` 保持不动，作为“改动前”的对照基线。
2. 需要回滚单个文件时，执行 `cp -p backup/<文件名>.py ./` 覆盖即可；整体回滚可一次复制全部 6 个文件。
3. 由于 `backup/` 与项目代码同级，注意不要让 IDE、`pytest` 收集或打包脚本把 `backup/` 当作源码目录扫描，否则可能出现同名模块被重复识别的问题。
4. 若后续又做了较大改动并希望保留新的基线，可在 `backup/` 之外另建带日期的目录（如 `backup_20250101/`），避免覆盖本次快照。
