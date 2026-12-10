# ST-Raptor 运行指令与参数说明

本文覆盖 ST-Raptor 项目根目录下的 5 个脚本：`table_preprocess.py`、`clean_cache.py`、`embedding.py`、`gradio_app.py`、`ai_evaluate.py`。内容说明每个脚本"怎么敲命令跑起来"、"能调哪些参数、默认值是什么"、"换参数反复运行时要注意什么"。

**一句话结论：这 5 个脚本都没有使用 `argparse`，也都不读 `sys.argv`。因此 `python xxx.py --参数 值` 这种写法不会生效（实测多余参数被静默忽略）。要"换参数多次运行"，只有三条路：改脚本里的 `main()`、用 `python -c` 直接调函数、或写一个几行的驱动脚本调用函数（推荐，见第 3.4 节）。**

---

## 1. 五个脚本的职责与入口

| 文件 | 职责 | 直接运行时的行为 | 是否有命令行参数 | 主要产物 |
| --- | --- | --- | --- | --- |
| `table_preprocess.py` | 把 Excel 表格解析成 HO-Tree（FeatureTree），导出 pkl / json / 文本 / 单元格向量 | `python table_preprocess.py` 走 `main()`：先清空 `CACHE_DIR`，再遍历硬编码目录下的 `*.xlsx` | 无 | `<pkl>/<名>.pkl`、`<json>/<名>.json`、`<str>/<名>.txt`、`<embedding>/<名>.embedding.json`，异常时追加 `./error.txt` |
| `clean_cache.py` | 清空缓存目录（递归删除目录内全部内容） | `python clean_cache.py` 清空 `CACHE_DIR` | 无 | 无（销毁性操作） |
| `embedding.py` | 向量化与相似度检索的底层库（单元格向量、top-k 匹配、按值裁剪 HO-Tree） | `python embedding.py` 只执行 `main3()` 这一个演示函数 | 无 | 无（一般是 `import` 使用） |
| `gradio_app.py` | Gradio Web 界面：上传表格 → 生成 HO-Tree → 自然语言提问 | `python gradio_app.py` 启动服务，监听 `0.0.0.0:7860` | 无（主机/端口写死在 `main()`） | `cache/temp.pkl`、`cache/temp.txt`、`cache/temp.json`、`cache/temp.embedding.json`、`log/temp.log`、`data/SSTQA/temp_tables/temp.xlsx` |
| `ai_evaluate.py` | LLM 判分 + METEOR/ROUGE/BLEU 评测 | `python ai_evaluate.py` **什么都不做**（文件里没有 `if __name__ == "__main__"`，也没有 `main()`），必须被调用 | 无 | 在 `output_dir` 下生成与输入同名的、带 `judge` 字段的 jsonl，指标打印到终端 |

---

## 2. 运行前提

### 2.1 目录与内部包

本目录只保存了这 5 个 `.py`。运行时还依赖项目中的其他包，缺失会直接 `ModuleNotFoundError`：

| 被 import 的东西 | 用在哪 | 用途 |
| --- | --- | --- |
| `utils.constants` | 5 个文件全部（`ai_evaluate.py` 用 `import *` 全量引入） | `CACHE_DIR`、`LOG_DIR`、`DELIMITER`、`EMBEDDING_TYPE`、`EMBEDDING_MODE_PATH`、`HTML/IMAGE/EXCEL_CACHE_DIR` |
| `utils.api_utils` | `embedding.py`、`ai_evaluate.py` | `embedding_generate()`（远程向量）、`llm_generate()`（判分） |
| `utils.prompt_template` | `ai_evaluate.py` | `evaluation_prompt`（判分提示词模板，含 `{a}`、`{b}` 占位符） |
| `table2tree.feature_tree` | `table_preprocess.py`、`embedding.py` | `FeatureTree`、`get_excel_feature_tree()` |
| `table2tree.extract_excel` | `gradio_app.py` | Excel 解析入口（再导出） |
| `query.primitive_pipeline` | `gradio_app.py` | `qa_RWP()` 问答主流程 |

### 2.2 第三方依赖

按各文件自身 `import` 语句归类（间接依赖另算：`table_preprocess.py` 会 `import embedding`，所以它也需要 `embedding.py` 那一套库）：

- `table_preprocess.py`：`loguru`、`tqdm`
- `clean_cache.py`：无
- `embedding.py`：`numpy`、`scikit-learn`、`torch`、`transformers`、`sentence-transformers`
- `gradio_app.py`：`gradio`、`pandas`、`tqdm`、`loguru`（另需 `openpyxl` 才能读 `.xlsx`）
- `ai_evaluate.py`：`tqdm`、`loguru`、`nltk`、`rouge-score`

`nltk` 的 METEOR 还需要分词/词表数据（`punkt`、`wordnet`），离线环境请提前离线下载 `nltk_data`，否则首次调用会因下载失败报错。

### 2.3 必须在项目根目录执行

这几个脚本大量使用**相对当前工作目录**的路径，换目录跑会把文件写到别处：

| 相对路径 | 出现位置 |
| --- | --- |
| `./error.txt` | `table_preprocess.excel2tree()` / `preprocess_one_pkl()` 异常时追加 |
| `cache/`、`log/` | `gradio_app.py` 的 `cache_dir`、`log_dir` |
| `data/SSTQA/temp_tables/` | `gradio_app.py` 的临时表格目录 |

所以统一用 `cd <项目根目录> && ...` 的方式串起命令，或 `cd` 之后把根目录固定为工作目录。

### 2.4 先确认环境常量

`utils/constants.py` 里的值决定了"清哪个缓存、模型从哪加载"：

```bash
cd /path/to/ST-Raptor
python -c "from utils.constants import CACHE_DIR, LOG_DIR, EMBEDDING_TYPE, EMBEDDING_MODE_PATH; print(CACHE_DIR); print(LOG_DIR); print(EMBEDDING_TYPE); print(EMBEDDING_MODE_PATH)"
```

- `EMBEDDING_TYPE == 'local'`：用 `SentenceTransformer(EMBEDDING_MODE_PATH)` 本地推理，**要求该路径下已有模型权重**；
- 其他取值：走 `utils.api_utils.embedding_generate()` 远程接口，需要可用的 API 配置；
- `CACHE_DIR` 就是 `clean_cache.py` 和 `table_preprocess.main()` 会**递归清空**的目录，动手前务必先打印确认。

---

## 3. 通用终端指令模版

### 3.1 最基本

```bash
cd /path/to/ST-Raptor
python table_preprocess.py
```

### 3.2 指定解释器 / 虚拟环境

```bash
cd /path/to/ST-Raptor
/path/to/venv/bin/python table_preprocess.py
# 或
conda run -n st-raptor python table_preprocess.py
```

### 3.3 后台运行 + 留日志（批量预处理、起服务时用）

```bash
cd /path/to/ST-Raptor
nohup python table_preprocess.py > /tmp/preprocess.log 2>&1 &
echo $! > /tmp/preprocess.pid
tail -f /tmp/preprocess.log          # 看进度
kill "$(cat /tmp/preprocess.pid)"    # 收工
```

后台跑时建议同时重定向 `PYTHONUNBUFFERED=1`，否则日志会攒着不刷新：

```bash
cd /path/to/ST-Raptor
PYTHONUNBUFFERED=1 nohup python table_preprocess.py > /tmp/preprocess.log 2>&1 &
```

### 3.4 换参数反复运行的三种写法

**写法 A：改脚本 `main()` 里的硬编码值。** 最少代码，但每次改参数都要动源文件，反复试验时容易改乱。

**写法 B：`python -c` 直接调函数。** 适合一次性尝试：

```bash
cd /path/to/ST-Raptor
python -c "from table_preprocess import excel2tree; excel2tree('data/SSTQA/table/1.xlsx', pkl_dir='out/pkl', json_dir='out/json', str_dir='out/str', embedding_dir='out/emb', structured=True, log=True)"
```

**写法 C：写驱动脚本（推荐）。** 参数外置、可反复调、不动源码。统一放 `/tmp`，把项目根目录加进 `sys.path`：

```python
# /tmp/run_preprocess.py
import argparse, glob, os, sys

sys.path.insert(0, "/path/to/ST-Raptor")   # 换成项目根目录
os.chdir("/path/to/ST-Raptor")             # 保证 cache/、log/、error.txt 落在项目根

from table_preprocess import process_excel_files

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--table-dir", default="data/SSTQA/table")
    p.add_argument("--out-root", default="out")
    p.add_argument("--structured", action="store_true")
    p.add_argument("--log", action="store_true")
    p.add_argument("--vlm-cache", action="store_true")
    p.add_argument("--no-embedding", action="store_true")
    a = p.parse_args()

    files = sorted(glob.glob(os.path.join(a.table_dir, "*.xlsx")))
    print(f"{len(files)} 个表格")
    process_excel_files(
        files,
        pkl_dir=os.path.join(a.out_root, "pkl"),
        json_dir=os.path.join(a.out_root, "json"),
        str_dir=os.path.join(a.out_root, "str"),
        embedding_dir=os.path.join(a.out_root, "emb"),
        convert_pkl=True, convert_json=True, convert_str=True,
        convert_embedding=not a.no_embedding,
        structured=a.structured, log=a.log, vlm_cache=a.vlm_cache,
    )

if __name__ == "__main__":
    main()
```

```bash
cd /path/to/ST-Raptor
python /tmp/run_preprocess.py --table-dir data/SSTQA/table --out-root out_A
python /tmp/run_preprocess.py --table-dir data/SSTQA/table --out-root out_B --structured --log
python /tmp/run_preprocess.py --out-root out_C --no-embedding
```

> 注意：驱动脚本里的 `convert_*` 参数**关掉输出并不等于可以省略目录**，`excel2tree()` 无论如何都会碰这四个目录（见 4.4 第 1 条）。

---

## 4. table_preprocess.py —— 表格预处理

### 4.1 作用

把 `.xlsx` 解析成 HO-Tree（`FeatureTree`），一次产出四类中间文件，供后续问答与评测使用。同时提供了"单文件 / 批量 / 多进程 / 从已有 pkl 补导出"四种入口。

### 4.2 入口指令模版

```bash
cd /path/to/ST-Raptor

# 基础：走 main()，无参数
python table_preprocess.py

# 带日志的后台批处理
PYTHONUNBUFFERED=1 nohup python table_preprocess.py > /tmp/preprocess.log 2>&1 &

# 传参请用驱动脚本或 python -c（本脚本不解析命令行参数）
python /tmp/run_preprocess.py --structured --log
```

`main()` 里写死的内容（要用就直接改这里，或改用 3.4 的写法 B/C）：

```python
dataset_dir   = '/home/zirui/SemiTableQA/data/wikitq-st-demo/'   # 作者本机路径
table_dir     = os.path.join(dataset_dir, 'table')        # 输入：*.xlsx
pkl_dir       = os.path.join(dataset_dir, 'pkl')
json_dir      = os.path.join(dataset_dir, 'json')
str_dir       = os.path.join(dataset_dir, 'str')
embedding_dir = os.path.join(dataset_dir, 'embedding')
# 每张表：convert_pkl/json/str/embedding 全 True，structured=False，log=True，vlm_cache=False
```

**这个路径是作者机器上的**。直接 `python table_preprocess.py` 时它先清空 `CACHE_DIR`，然后 `glob` 一个不存在的目录得到空列表，于是"清完缓存、什么也不做、退出码 0"——很容易误以为跑成功了。实测就是如此。

### 4.3 完整参数列表

#### 4.3.1 `excel2tree(...)` —— 单文件核心函数

```python
excel2tree(file, pkl_dir=None, convert_pkl=True, json_dir=None, convert_json=True,
           str_dir=None, convert_str=True, embedding_dir=None, convert_embedding=True,
           structured=False, log=False, vlm_cache=False)
```

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `file` | str | 必填 | 输入 Excel 路径。**假定结尾是 `.xlsx`**，内部用 `basename(file)[:-5]` 取表名 |
| `pkl_dir` | str | `None` | `FeatureTree` 对象的 pickle 输出目录；不存在时用 `os.mkdir()` 创建（只建一层） |
| `convert_pkl` | bool | `True` | 是否写 `<pkl_dir>/<表名>.pkl` |
| `json_dir` | str | `None` | HO-Tree 序列化 JSON 的输出目录（源码类型标注误写成 `bool`，实际按路径用） |
| `convert_json` | bool | `True` | 是否写 `<json_dir>/<表名>.json`（`indent=4`、`ensure_ascii=False`） |
| `str_dir` | str | `None` | HO-Tree 文本形式的输出目录 |
| `convert_str` | bool | `True` | 是否写 `<str_dir>/<表名>.txt` |
| `embedding_dir` | str | `None` | 单元格向量缓存目录 |
| `convert_embedding` | bool | `True` | 是否对 `f_tree.all_value_list()` 全量向量化并写 `<embedding_dir>/<表名>.embedding.json` |
| `structured` | bool | `False` | 传给 `get_excel_feature_tree()` 的表格形态开关。`False` = 半结构化表格（作者默认场景），`True` = 规整结构化表格。**函数注释写"Defaults to True"，以代码 `False` 为准** |
| `log` | bool | `False` | 是否输出解析过程日志（`main()` 里用的是 `True`） |
| `vlm_cache` | bool | `False` | VLM 解析阶段是否复用缓存；表格里有图片/复杂版面时才有关 |
| 返回值 | `FeatureTree` 或 `None` | — | 正常解析返回树对象；**若目标产物已全部存在则直接 `return`（即 `None`）**；异常时也返回 `None` 并往 `./error.txt` 追加一行 |

#### 4.3.2 `process_excel_files(files, ...)` —— 串行批量

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `files` | list[str] | 必填 | Excel 路径列表，内部用 `tqdm` 显示进度 |
| `pkl_dir` / `json_dir` / `str_dir` / `embedding_dir` | str | `None` | 同 4.3.1，但这里用 `makedirs(exist_ok=True)`，可以建多层目录 |
| `convert_pkl` / `convert_json` / `convert_str` / `convert_embedding` | bool | 全 `True` | 同 4.3.1 |
| `structured` | bool | `False` | 同 4.3.1，**这个入口会正确转发** |
| `log` | bool | `False` | 同 4.3.1 |
| `vlm_cache` | bool | `False` | 同 4.3.1 |

#### 4.3.3 `preprocess_one_pkl(...)` —— 由已有 pkl 导出其余格式

```python
preprocess_one_pkl(file, json_dir=None, convert_json=True, str_dir=None,
                   convert_str=True, embedding_dir=None, convert_embedding=True)
```

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `file` | str | 必填 | 已存在的 `.pkl` 路径，表名取 `basename(file)[:-4]` |
| `json_dir` | str | `None` | JSON 输出目录 |
| `convert_json` | bool | `True` | 是否导出 JSON（**存在目录写错的 bug，见 4.4 第 7 条**） |
| `str_dir` | str | `None` | 文本输出目录（当前实现不会往里写文件） |
| `convert_str` | bool | `True` | 是否导出文本形式 |
| `embedding_dir` | str | `None` | 向量输出目录 |
| `convert_embedding` | bool | `True` | 是否重算并写向量 |

#### 4.3.4 `process_pkl_files(files, ...)` —— 批量调用 4.3.3

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `files` | list[str] | 必填 | pkl 路径列表 |
| `json_dir` / `str_dir` / `embedding_dir` | str | `None` | 输出目录，`makedirs(exist_ok=True)` |
| `convert_json` / `convert_str` / `convert_embedding` | bool | 全 `True` | 同 4.3.3 |
| `log` | bool | `False` | **仅为接口对齐而保留，函数体内未使用** |
| `vlm_cache` | bool | `False` | 同上，未使用 |

#### 4.3.5 `multi_process_process_excels(files, ...)` —— 多进程批量

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `files` | list[str] | 必填 | Excel 路径列表 |
| `pkl_dir` / `json_dir` / `str_dir` / `embedding_dir` | str | `None` | 同 4.3.1 |
| `convert_pkl` / `convert_json` / `convert_str` / `convert_embedding` | bool | 全 `True` | 同 4.3.1 |
| `structured` | bool | `False` | **声明了但不会生效**（未传入子进程，见 4.4 第 6 条） |
| `log` | bool | `False` | 实际会被当成 `structured` 收到（同上） |
| `vlm_cache` | bool | `False` | 实际会被当成 `log` 收到（同上） |
| `n` | int | `6` | 进程池大小，即 `multiprocessing.Pool(processes=n)` |

#### 4.3.6 `multi_process_process_pkls(files, ..., n=6)`

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `files` | list[str] | 必填 | pkl 路径列表 |
| `json_dir` / `str_dir` / `embedding_dir` | str | `None` | 输出目录 |
| `convert_json` / `convert_str` / `convert_embedding` | bool | 全 `True` | 同 4.3.3 |
| `n` | int | `6` | 进程池大小（这个入口的参数顺序是对的） |

### 4.4 换参数运行的主意事项（均为实测结论）

1. **四个目录必须给出真实路径**，即使对应的 `convert_*` 是 `False`。`excel2tree()` 开头会无条件执行 `os.path.exists(pkl_dir)` 等四行，传 `None` 直接报
   `TypeError: stat: path should be string, bytes, os.PathLike or integer, not NoneType`。
2. **目录只能建一层**：`excel2tree()` 用 `os.mkdir()`，父目录不存在会
   `FileNotFoundError: [Errno 2] No such file or directory: 'out2/pkl'`。批量入口用的是 `makedirs`，没有这个限制。
3. **产物齐全时会短路并返回 `None`**：跑第二遍同样的命令，日志不再输出、返回 `None`。依赖返回值的代码必须先判空。
4. **换 `structured` / `log` / `vlm_cache` 重跑不会生效**：跳过判断只看"四个目标文件是否都已存在"，不看参数是否变化。要重新生成，得先删掉该表的 4 个产物文件，或换一组输出目录。实测把 `structured=True` 加到已有产物的表上，函数直接返回 `None`，文件一个都没重写。
5. **表名截断假定 `.xlsx`**：`basename(file)[:-5]` 对 `v1.2.xls` 会截成 `v1.`，产物变成 `v1..pkl`。非 `.xlsx` 文件请先统一转格式或改名。
6. **多进程入口参数错位（实测）**：`multi_process_process_excels()` 组装的 `starmap` 元组比 `excel2tree()` 少一个 `structured`，导致位置整体前移——调用时写 `structured=False, log=True, vlm_cache=False`，子进程实际收到的是 `structured=True, log=False, vlm_cache=False`（`vlm_cache` 永远取默认 `False`）。要用多进程又需要这些开关，改用自己的池：

```python
from functools import partial
from multiprocessing import Pool
from table_preprocess import excel2tree

fn = partial(excel2tree, pkl_dir="out/pkl", json_dir="out/json", str_dir="out/str",
             embedding_dir="out/emb", structured=True, log=True, vlm_cache=False)
with Pool(8) as pool:
    pool.map(fn, files)
```

   或者干脆用 `process_excel_files(..., structured=True, log=True, vlm_cache=True)` 串行跑（参数转发正确，只是慢）。
7. **`preprocess_one_pkl()` 有两个目录写反**：`convert_json` 分支把 `tree_str` 写到了 `json_dir` 下的 `.txt`，`convert_str` 分支把 `tree_json` 写到 `json_dir` 下的 `.json`，`str_dir` 实际收不到文件。结果 JSON/文本仍能生成，但都在 `json_dir` 里；需要 `str_dir` 有文件时请改用 `excel2tree()`。
8. **异常被吞**：解析失败只往 `./error.txt` 追加一行、`traceback` 打到 stderr，函数返回 `None`，批量跑不会中断。跑完建议 `cat error.txt` 检查（注意是相对当前工作目录）。
9. **`main()` 会先清空 `CACHE_DIR`**：`main()` 第一行就是 `clear_cache_folder(CACHE_DIR)`，误跑可能清掉正在复用的 VLM 缓存。

### 4.5 常见参数组合

| 目标 | 参数组合 | 备注 |
| --- | --- | --- |
| 只要树结构，不要向量（省时间/省 API 额度） | `convert_embedding=False`，其余默认 | 仍要传 `embedding_dir` 路径 |
| 只留 pkl 供后续复用 | `convert_pkl=True, convert_json=False, convert_str=False, convert_embedding=False` | 空目录仍会被创建 |
| 规整（非半结构化）表格 | `structured=True` | 换参数重跑前先删旧产物 |
| 排查解析问题 | `log=True` | 会输出较详细过程日志 |
| 表格含图片、反复调试同一张表 | `vlm_cache=True` | 省掉重复 VLM 调用 |
| 大批量（且不需要 `structured` 等开关） | `multi_process_process_excels(files, ..., n=8)` | 见 4.4 第 6 条限制 |
| 已有 pkl，只想补导出文本/JSON | `process_pkl_files(files, json_dir=..., str_dir=..., embedding_dir=...)` | 注意 4.4 第 7 条 |

---

## 5. clean_cache.py —— 清空缓存

### 5.1 作用

递归删除某个目录下的全部文件与子目录（目录本身保留）。`main()` 固定作用于 `utils.constants.CACHE_DIR`。

### 5.2 入口指令模版

```bash
cd /path/to/ST-Raptor

# 清默认缓存目录（CACHE_DIR）
python clean_cache.py

# 清别的目录（用函数调用，别改 main）
python -c "from clean_cache import clear_cache_folder; clear_cache_folder('/path/to/other/cache')"
```

### 5.3 完整参数列表

| 函数 | 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- | --- |
| `clear_cache_folder(folder_path)` | `folder_path` | str | 必填 | 要清空的目录。存在则逐项删除（文件 `os.remove`，子目录 `shutil.rmtree`），打印 `缓存文件夹 '<路径>' 已清空。`；不存在则打印 `文件夹 '<路径>' 不存在。`；异常时打印 traceback 与 `清空缓存文件夹时发生错误: ...` |
| `main()` | 无 | — | — | 只调用 `clear_cache_folder(CACHE_DIR)`。源码里 `HTML_CACHE_DIR` / `IMAGE_CACHE_DIR` / `EXCEL_CACHE_DIR` 三行被注释掉了，需要时取消注释 |

### 5.4 注意事项

- **没有任何二次确认，删除不可恢复。** 执行前先打印确认：
  `python -c "from utils.constants import CACHE_DIR; print(CACHE_DIR)"`
- 若同时想清图片/网页/Excel 缓存，取消 `main()` 里对应注释行，或直接
  `python -c "from clean_cache import clear_cache_folder; from utils.constants import HTML_CACHE_DIR, IMAGE_CACHE_DIR, EXCEL_CACHE_DIR as E; [clear_cache_folder(p) for p in (HTML_CACHE_DIR, IMAGE_CACHE_DIR, E)]"`。
- 这是 `table_preprocess.main()` 的第一步，所以"只是跑一下预处理"也会清缓存。

---

## 6. embedding.py —— 向量与相似度检索

### 6.1 作用

提供 `EmbeddingModel` 单例（本地 SentenceTransformer 或远程 embedding API 两种后端）和一批工具函数：单元格向量生成/存取、top-k 相似值检索、按检索结果裁剪 HO-Tree 的 JSON。

### 6.2 入口指令模版

```bash
cd /path/to/ST-Raptor

# 直接运行只执行 main3()（top1_match 小演示），不会做别的
python embedding.py

# 想跑 main()/main2()：改 __main__ 块里注释掉的那两行，或用 -c 调
python -c "import embedding; embedding.main()"

# 常用姿势：在驱动脚本里 import 使用
python /tmp/run_embedding_probe.py
```

`__main__` 块现状：

```python
if __name__ == "__main__":
    # main()
    # main2()
    main3()
```

### 6.3 完整参数列表

#### 6.3.1 `EmbeddingModel` 方法

| 方法 | 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- | --- |
| `EmbeddingModel()` | 无 | — | — | 单例：`__new__` 复用 `_instance`。`EMBEDDING_TYPE == 'local'` 时加载 `SentenceTransformer(EMBEDDING_MODE_PATH)` |
| `get_entity_embedding(entity_list)` | `entity_list` | list | 必填 | 逐个文本转向量；空串会被替换成 `"#"`；local 走本地模型，否则走 `embedding_generate()` |
| `get_embedding_dict(entity_list)` | `entity_list` | list | 必填 | 返回 `{文本: 向量list}`，供落盘 |
| `save_embedding_dict(embedding_dict, output_file)` | `embedding_dict` | dict | 必填 | 待保存的字典 |
| | `output_file` | str | 必填 | 输出 JSON 路径（`ensure_ascii=False`） |
| `load_embedding_dict(input_file)` | `input_file` | str | 必填 | 读 JSON，值转成 `np.array` |
| `split_embedding_dict(embedding_dict)` | `embedding_dict` | dict | 必填 | 拆成 `(文本列表, 向量列表)`，保持插入顺序 |
| `one_to_many_semilarity(value, value_list=None, embedding_cache_file=None)` | `value` | str | 必填 | 查询串 |
| | `value_list` | list | `None` | 候选值列表；与 `embedding_cache_file` **二选一** |
| | `embedding_cache_file` | str | `None` | 预生成的 `.embedding.json`；给了就忽略 `value_list` |
| | 返回值 | list | — | 相似度分数（乘 100）。无缓存时是 `1×N` 的嵌套列表，如 `[[100.0, 90.0, 0.0]]` |
| `topk_match(entities, table=None, k=10, embedding_cache_file=None)` | `entities` | list | 必填 | 查询实体列表 |
| | `table` | list | `None` | 候选值列表；与缓存文件二选一；为 `None`/空时原样返回 `[[x], ...]` |
| | `k` | int | `10` | 每个实体返回的候选数；**大于候选集长度时不补齐**，只返回实际数量 |
| | `embedding_cache_file` | str | `None` | 缓存文件路径 |
| | 返回值 | list[list] | — | 每个实体一个 top-k 值列表，如 `[['A', 'B']]` |
| `top1_match(entities, table=None, embedding_cache_file=None)` | 同上（无 `k`） | — | — | `topk_match(k=1)` 后展平成一维，如 `['A', 'A']` |

#### 6.3.2 模块级函数

| 函数 | 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `average_pool(last_hidden_states, attention_mask)` | 两个 Tensor | 必填 | 按 attention mask 做平均池化，把逐 token 向量压成句向量 |
| `get_detailed_instruct(task_description, query)` | 两个 str | 必填 | 拼成 `Instruct: ...\nQuery: ...` 的指令式输入 |
| `find_topk_indices(lst, k)` | `lst` list、`k` int | 必填 | 用 `heapq.nlargest` 返回 top-k 的下标 |
| `calculate_topk_similarity(query_vectors, target_vectors, topk=6)` | 两个向量矩阵、`topk` int | `topk=6` | 余弦相似度后取 top-k，返回 `(索引列表, 分数列表)`，均按分数降序 |
| `match_sub_table(entities, f_tree)` | 实体列表、`FeatureTree` | 必填 | 用 `f_tree.body_value_list()` 做 `topk_match`（`k` 用默认 10） |
| `flatten_nested_list(value)` | 任意嵌套 list | 必填 | 拍平成一维 |
| `get_sub_json(values, json_dict)` | 值集合、HO-Tree JSON | 必填 | 深度遍历，只保留命中 `values` 的键值，返回裁剪后的 JSON |
| `demo()` | 无 | — | `transformers` 远程模型示例，需联网下载 `intfloat/multilingual-e5-large-instruct` |
| `main()` | 无 | — | `one_to_many_semilarity` 演示（中文问题 + 4 个候选） |
| `main2()` | 无 | — | 缓存文件 vs 内存表两种 top-k 对比；**里面写死了作者 macOS 路径 `/Users/tangzirui/...`，直接跑会 `FileNotFoundError`** |
| `main3()` | 无 | — | 当前 `__main__` 实际执行的演示：`top1_match(["1","2"], ["1","2","3","4"])`，输出 `['1', '2']` |

### 6.4 换参数运行示例

```python
# /tmp/run_embedding_probe.py
import sys
sys.path.insert(0, "/path/to/ST-Raptor")
from embedding import EmbeddingModel

m = EmbeddingModel()

print(m.topk_match(entities=["城乡居民养老"], table=["预算整体情况", "城乡居民养老", "财政供养人数"], k=2))
print(m.top1_match(entities=["城乡居民养老"], table=["预算整体情况", "城乡居民养老"]))
print(m.top1_match(entities=["城乡居民养老"], embedding_cache_file="out/emb/1.embedding.json"))
print(m.one_to_many_semilarity("财政供养人数是多少？", ["这个问题问的是编制人数", "这个问题问的是预算"]))
```

```bash
cd /path/to/ST-Raptor
python /tmp/run_embedding_probe.py
```

### 6.5 注意事项

- **`table` 与 `embedding_cache_file` 二选一**，都不要时 `topk_match` 会把实体自身返回（`[['q'], ['A']]`）；`value_list` 与缓存文件同时给时以缓存文件为准。
- 两种"候选来源"的返回顺序不同：直接给 `table` 时按你给的顺序；给缓存文件时按 JSON 里的键顺序。想稳定复现排序请固定候选顺序。
- `EMBEDDING_TYPE != 'local'` 时构造函数才会设置 `self.similarity`；本地分支不使用它，所以本地跑没问题，但**自己写的代码别在 local 模式下直接引用 `model.similarity`**。
- 这个文件是库，不是脚本：它没有 `argparse`，所有参数都在函数签名里。

---

## 7. gradio_app.py —— Web 界面问答

### 7.1 作用

起一个 Gradio 页面：上传 `.xlsx` → 生成 HO-Tree（左边 JSON 面板展示）→ 输入问题拿答案与可靠性。也可以不启动界面，直接调 `answer_question()` 做命令行问答。

### 7.2 入口指令模版

```bash
cd /path/to/ST-Raptor

# 前台启动，浏览器访问 http://localhost:7860
python gradio_app.py

# 后台启动并留日志
PYTHONUNBUFFERED=1 nohup python gradio_app.py > /tmp/gradio.log 2>&1 &

# 换端口/只监听本机（不改源码）
python -c "import gradio_app as g; g.create_interface().launch(server_name='127.0.0.1', server_port=7861, share=False)"
```

`main()` 里的启动参数是写死的：

```python
demo.launch(server_name="0.0.0.0", server_port=7860, share=False, debug=True, show_error=True)
```

另外注册了 `SIGINT`/`SIGTERM` 和 `atexit` 钩子，退出时都会调用 `clear_all()`。

### 7.3 完整参数列表

#### 7.3.1 `answer_question(...)` —— 单条问答（可用于命令行批处理）

```python
answer_question(qa_pair, table_file, cache_dir,
                enable_query_decompose=True, enable_emebdding=True, log_dir=LOG_DIR)
```

| 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `qa_pair` | dict | 必填 | 至少含 `query` 键；函数会往里写 `reliability`、`model_output` 并返回该 dict |
| `table_file` | str | 必填 | 原始表格路径，透传给 `qa_RWP(table_file=...)` |
| `cache_dir` | str | 必填 | 中间结果目录；**固定读 `<cache_dir>/temp.pkl` 和 `<cache_dir>/temp.embedding.json`**，与 `qa_pair` 里的 id 无关 |
| `enable_query_decompose` | bool | `True` | 是否启用问题分解机制 |
| `enable_emebdding` | bool | `True` | 是否启用向量检索（**注意源码拼写就是 `enable_emebdding`，调用时必须照抄这个拼写**） |
| `log_dir` | str | `LOG_DIR` | 日志目录，日志写到 `<log_dir>/temp.log` |

返回值：传入的 `qa_pair`，新增 `reliability`（可靠性）与 `model_output`（答案）两个字段。实测返回键为 `['id', 'model_output', 'query', 'reliability', 'table_id']`。

#### 7.3.2 其余函数

| 函数 | 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `process_table_for_tree(file)` | `file` | 必填 | Gradio `File` 对象（用 `.name` 取路径）。先 `clear_all()`，把文件复制成 `data/SSTQA/temp_tables/temp.xlsx`，解析后写 `cache/temp.pkl`、`cache/temp.txt`、`cache/temp.json`、`cache/temp.embedding.json`，返回 `tree_json`；`file` 为 `None` 时返回提示字符串 |
| `process_question_only(question)` | `question` | 必填 | 固定读 `data/SSTQA/temp_tables/temp.xlsx`，以 `enable_emebdding=True, enable_query_decompose=True` 调 `answer_question()`，返回 `答案: ...\n\n可靠性: ...`；表格缺失/问题为空时给提示 |
| `clear_all()` | 无 | — | 删除并重建 `data/SSTQA/temp_tables`、清空 `log/` 下文件、清空 `cache/` 下文件与子目录；返回 `(None, "", "", {})` |
| `create_interface()` | 无 | — | 构建 `gr.Blocks`（标题 `ST-Raptor 表格问答系统`、`Soft` 主题、自定义 CSS），返回 demo 对象，不启动服务 |
| `main()` | 无 | — | 打印启动信息 + 注册清理钩子 + `demo.launch(...)`（主机/端口写死） |

界面上绑定的三个事件：`上传` → `process_table_for_tree`；`提交问题` → `process_question_only`；`清除` → `clear_all`。

### 7.4 命令行批量问答示例（不开界面）

`answer_question()` 只依赖 `cache/temp.pkl`、`cache/temp.embedding.json` 和表格原文件，所以可以在脚本里循环调用。因为路径写死为 `temp.*`，**每换一张表都要先把该表的 pkl 与向量复制成 `temp.*`**：

```python
# /tmp/run_qa_batch.py
import json, os, shutil, sys

sys.path.insert(0, "/path/to/ST-Raptor")
os.chdir("/path/to/ST-Raptor")
from gradio_app import answer_question

TABLE = "data/SSTQA/table/1.xlsx"
os.makedirs("cache", exist_ok=True)
shutil.copy("out/pkl/1.pkl", "cache/temp.pkl")
shutil.copy("out/emb/1.embedding.json", "cache/temp.embedding.json")
os.makedirs("log", exist_ok=True)

questions = ["销售总额是多少？", "哪个产品销量最高？"]
out = []
for i, q in enumerate(questions):
    res = answer_question(
        qa_pair={"id": str(i), "table_id": "1", "query": q},
        table_file=TABLE, cache_dir="cache",
        enable_query_decompose=True, enable_emebdding=True, log_dir="log",
    )
    out.append(res)
    print(res["query"], "->", res["model_output"], "|", res["reliability"])

with open("/tmp/qa_out.jsonl", "w", encoding="utf-8") as f:
    for r in out:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
```

### 7.5 注意事项

- **必须先"上传"再提问**：`process_question_only()` 不接收表格，固定读 `temp.xlsx`；每次上传都会先 `clear_all()`，前一轮的缓存会被清掉。
- **不要并发多用户/多表**：所有中间文件都叫 `temp`，两个请求同时跑会互相覆盖。
- **端口被占用**时用 7.2 的第三条命令换端口；`share=False` 不生成公网链接，`0.0.0.0` 会监听所有网卡，只在本机用建议改成 `127.0.0.1`。
- **`LOG_DIR` 与 `time` 是靠星号导入"漏"进来的**：`gradio_app.py` 自己只 `from utils.constants import DELIMITER`，签名默认值却用了 `LOG_DIR`，函数体里还用了 `time.time()`，两者都没有在本文件导入。实测在只提供 5 个脚本的精简环境里 `import gradio_app` 会直接 `NameError: name 'LOG_DIR' is not defined`（补上 `LOG_DIR` 后又在 `time.time()` 处 `NameError: name 'time' is not defined`）。它之所以在原项目能跑，是因为 `from query.primitive_pipeline import *` / `from table2tree.extract_excel import *` 把这些名字带进了本模块命名空间。改动这些模块的导入方式时要留意，稳妥做法是在本文件显式写 `import time` 和 `from utils.constants import LOG_DIR, DELIMITER`。

---

## 8. ai_evaluate.py —— 评测

### 8.1 作用

读一批模型输出（jsonl），逐条让 LLM 判对错（`judge` 字段），再算 Accuracy、METEOR、ROUGE-1/2/L、BLEU-4 并打印。

### 8.2 入口指令模版

**这个文件没有入口块**，`python ai_evaluate.py` 只会定义函数然后退出（无输出、退出码 0）。必须显式调用：

```bash
cd /path/to/ST-Raptor

# 单个结果文件
python -c "from ai_evaluate import evaluate; evaluate('results/1.jsonl', 'eval_out')"

# 整个目录（推荐写成驱动脚本）
python /tmp/run_eval.py
```

```python
# /tmp/run_eval.py
import glob, os, sys

sys.path.insert(0, "/path/to/ST-Raptor")
os.chdir("/path/to/ST-Raptor")
from ai_evaluate import evaluate

for f in sorted(glob.glob("results/*.jsonl")):
    evaluate(f, "eval_out")
```

### 8.3 完整参数列表

| 函数 | 参数 | 类型 | 默认值 | 说明 |
| --- | --- | --- | --- | --- |
| `evaluate(input_file, output_dir)` | `input_file` | str | 必填 | 输入 jsonl，一行一个 JSON 对象 |
| | `output_dir` | str | 必填 | 输出目录（不存在则 `os.mkdir()`，只建一层）；输出文件名为 `<output_dir>/<输入文件名>`，逐行追加带 `judge` 的记录 |
| `is_equal(a, b)` | `a` | str | 必填 | 参考答案 |
| | `b` | str | 必填 | 模型答案；内部用 `evaluation_prompt.format(a=a, b=b)` 调 `llm_generate()`，返回判分文本 |
| `calculate_meteor(reference, hypothesis)` | `reference` | str | 必填 | 先用 `nltk.word_tokenize` 分词，再算 METEOR |
| | `hypothesis` | str | 必填 | 模型输出 |
| `calculate_rouge(reference, hypothesis)` | `reference` / `hypothesis` | str | 必填 | 返回 `{"ROUGE-1": f, "ROUGE-2": f, "ROUGE-L": f}`（`use_stemmer=True`） |
| `calculate_bleu(reference, hypothesis)` | `reference` | str 或 list | 必填 | 支持多参考；`hypothesis` 为模型输出；BLEU-4，权重 `(0.25, 0.25, 0.25, 0.25)` |

输入 jsonl 的字段：

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `id` | 是 | 断点续跑的去重依据，同一 `id` 已判分则跳过 |
| `label` | 是 | 标准答案 |
| `model_output` | 是 | 模型答案；**文件名包含 `tablellama` 时只取前 `len-4` 个字符**（去掉末尾标记） |
| `judge` | 否 | 由本脚本写入；只要字符串里含 `T` 就算答对 |

### 8.4 换参数运行示例

```bash
cd /path/to/ST-Raptor

# 评测一个文件，结果落到 eval_out/
python -c "from ai_evaluate import evaluate; evaluate('results/qwen_1.jsonl', 'eval_out')"

# 同一文件再跑：按 id 续跑，不会重复判分、不会重复追加
python -c "from ai_evaluate import evaluate; evaluate('results/qwen_1.jsonl', 'eval_out')"

# 换个输出目录 = 全部重新判分（会重新调用 LLM）
python -c "from ai_evaluate import evaluate; evaluate('results/qwen_1.jsonl', 'eval_out_v2')"

# 只算指标、不再调用 LLM：把已判分结果同时作为输入与输出目录
# （输出目录里已有同 id 记录，全部命中后判分被跳过，只剩指标计算）
python -c "from ai_evaluate import evaluate; evaluate('eval_out/qwen_1.jsonl', 'eval_out')"
```

断点续跑的判定只认"输出目录里同名文件中的 `id`"：实测 3 条已判分数据再跑一次时 `is_equal()` 调用 0 次；把它们换个新输出目录则会重新判分（3 次调用）。所以"换个目录跑一遍"并不等于"复用已有判分"。

### 8.5 输出示例

每个指标打印一行，格式为 `<输入文件名> <指标名>: <数值>`：

```
qwen_1.jsonl Accuracy: <0~1>
qwen_1.jsonl METEOR: <0~1>
qwen_1.jsonl ROUGE-1: <0~1>
qwen_1.jsonl ROUGE-2: <0~1>
qwen_1.jsonl ROUGE-L: <0~1>
qwen_1.jsonl BLEU: <0~1>
```

（此处只给格式：数值取决于判分结果与数据，离线校验用的是桩替身，不构成真实评测结论。）

### 8.6 注意事项

- **空输入会崩**：`res` 为空时 `total = 0`，算 Accuracy 处直接 `ZeroDivisionError: division by zero`（实测）。
- **字段缺失也会走到这个崩溃**：某行缺 `label`/`model_output` 时，`is_equal()` 抛 `KeyError`，被 `except` 吞掉后 `continue`，该行不入 `res`；若所有行都如此，`res` 为空，最后仍是 `ZeroDivisionError`。所以终端先看到 `'label'` 之类的报错、再看到除零，多半是输入字段不全。跑之前先校验 `id`/`label`/`model_output` 三个字段。
- **`output_dir` 与输入同目录会改写原文件**：输出文件名与输入同名，同目录运行时会把 `judge` 字段追加写回原文件（已有同 `id` 的行不会重复追加）。想保留干净的原始输出就分开目录；想"只算指标"则正好利用这一点（见 8.4）。
- **`judge` 判定很宽**：`if "T" in row["judge"]`，判分文本里任何位置出现大写 `T`（比如 `TRUE`、`It is True.`）都算对，判分提示词要约束模型只回 `T`/`F`。
- 指标在 `res` 上计算，`res` 同时包含本次新判分和文件里已有的历史行，所以续跑后指标是**全量**的。
- METEOR 依赖 `nltk` 的 `punkt`/`wordnet` 数据；离线环境先备好 `nltk_data`，否则这一步报错。
- `evaluate()` 里 `os.mkdir()` 只建一层，输出目录用多级路径时先手动 `mkdir -p`。

---

## 9. 典型组合流程

### 9.1 预处理 → 起界面问答

```bash
cd /path/to/ST-Raptor

# 1) 清缓存（可选，先确认 CACHE_DIR 指向哪）
python -c "from utils.constants import CACHE_DIR; print(CACHE_DIR)"
python clean_cache.py

# 2) 预处理（先把 main() 里的 dataset_dir 改成自己的数据目录，或用 /tmp/run_preprocess.py）
python table_preprocess.py

# 3) 起界面，浏览器打开 http://localhost:7860
python gradio_app.py
```

### 9.2 预处理 → 命令行批量问答 → 评测

```bash
cd /path/to/ST-Raptor

python /tmp/run_preprocess.py --table-dir data/SSTQA/table --out-root out
python /tmp/run_qa_batch.py                  # 产出 /tmp/qa_out.jsonl

# 评测前按 id 把标准答案并入（evaluate 需要 label 字段，见 8.6）
python /tmp/merge_label.py                   # 产出 /tmp/qa_out_labeled.jsonl

python -c "from ai_evaluate import evaluate; evaluate('/tmp/qa_out_labeled.jsonl', 'eval_out')"
```

注意：`answer_question()` 产出的行只有 `id`、`query`、`model_output`、`reliability`，**没有 `label`**，直接送进 `evaluate()` 会因缺字段而崩。`/tmp/merge_label.py` 就是下面这段，标注文件路径按自己的数据改：

```python
# /tmp/merge_label.py
import json

gold = {}
for line in open("data/SSTQA/qa/1.jsonl", encoding="utf-8"):
    row = json.loads(line)
    gold[row["id"]] = row["label"]

with open("/tmp/qa_out_labeled.jsonl", "w", encoding="utf-8") as out:
    for line in open("/tmp/qa_out.jsonl", encoding="utf-8"):
        row = json.loads(line)
        row["label"] = gold[row["id"]]
        out.write(json.dumps(row, ensure_ascii=False) + "\n")
```

---

## 10. 参数速查总表（按"是否需要传参"归类）

| 场景 | 命令 | 关键参数 |
| --- | --- | --- |
| 全量预处理（默认设置） | `python table_preprocess.py` | 无（全在 `main()` 里） |
| 指定输入/输出目录批量预处理 | `python /tmp/run_preprocess.py --table-dir ... --out-root ...` | `files`、`pkl_dir`、`json_dir`、`str_dir`、`embedding_dir` |
| 单表、规整表格、要日志 | `excel2tree(file, ..., structured=True, log=True)` | `structured`、`log` |
| 单表、不生成向量 | `excel2tree(file, ..., convert_embedding=False)` | `convert_embedding` |
| 复用 VLM 缓存 | `excel2tree(file, ..., vlm_cache=True)` | `vlm_cache` |
| 多进程批处理 | `multi_process_process_excels(files, ..., n=8)` | `n`（注意 4.4 第 6 条） |
| 已有 pkl 补导出 | `process_pkl_files(files, ...)` | `json_dir`、`str_dir`、`embedding_dir` |
| 清缓存 | `python clean_cache.py` | 无；换目录用 `clear_cache_folder(path)` |
| 查向量相似度 | `EmbeddingModel().topk_match(entities, table, k)` | `k`、`table` / `embedding_cache_file` |
| 起 Web 界面 | `python gradio_app.py` | 无；换端口用 `create_interface().launch(...)` |
| 单条命令行问答 | `answer_question(qa_pair, table_file, cache_dir)` | `enable_query_decompose`、`enable_emebdding`、`log_dir` |
| 评测一个结果文件 | `evaluate(input_file, output_dir)` | `output_dir` 决定是否重新判分 |

---

## 11. 报错对照表

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'utils' / 'table2tree' / 'query'` | 不在项目根目录执行，或项目包没同步过来 | `cd` 到项目根目录；确认这些包存在 |
| `TypeError: stat: path should be string, bytes, os.PathLike or integer, not NoneType` | `excel2tree()` 的四个目录参数传了 `None` | 四个目录都要给真实路径，哪怕对应 `convert_*` 是 `False` |
| `FileNotFoundError: ... 'out2/pkl'`（`os.mkdir` 处） | `excel2tree()` 只建一层目录 | 先 `mkdir -p` 父目录，或改用 `process_excel_files` |
| 第二遍跑没有日志、返回 `None` | 四类产物已存在，函数短路跳过 | 删掉该表产物，或换输出目录 |
| 改了 `structured` 但结果没变 | 同上，跳过判断不看参数 | 删产物后重跑 |
| `NameError: name 'LOG_DIR' is not defined` / `name 'time' is not defined` | `gradio_app.py` 依赖星号导入带入的名字 | 在 `gradio_app.py` 显式 `import time`、`from utils.constants import LOG_DIR` |
| 端口占用 / 打不开 7860 | 端口写死在 `main()` | `create_interface().launch(server_port=7861)` |
| `python table_preprocess.py` 秒退、无输出 | `main()` 里是作者本机路径，`glob` 为空 | 改 `dataset_dir` 或用驱动脚本 |
| 评测 `ZeroDivisionError` | 输入 jsonl 为空或全部被跳过 | 检查文件内容与字段 |
| METEOR 报缺少 `punkt`/`wordnet` | `nltk_data` 未准备 | 离线安装 nltk 数据 |
| 表格含图片时解析慢/重复调用 | 未开 VLM 缓存 | `vlm_cache=True` |

---

## 12. 关于本文结论的来源

- 参数、默认值、返回行为均逐行核对源码（`table_preprocess.py`、`clean_cache.py`、`embedding.py`、`gradio_app.py`、`ai_evaluate.py`），并用 AST 提取全部函数签名复核，未凭印象补写。
- 文中的"实测"结论，是在 `/tmp` 里用桩模块（`utils`、`table2tree`、`query`、`loguru`、`tqdm`、`numpy`、`torch`、`transformers`、`sentence-transformers`、`gradio`、`pandas`、`nltk`、`rouge_score` 的最小替身）导入这 5 个真实脚本后运行得到的，覆盖：目录传 `None` 报错、`os.mkdir` 只建一层、产物齐全返回 `None`、换 `structured` 不重跑、`.xls` 表名被截成 `v1.`、多进程参数错位（传 `structured=False, log=True` 实际收到 `structured=True, log=False`、`vlm_cache` 恒 `False`）、`preprocess_one_pkl` 目录写反、`clear_all()` 清理范围、`answer_question()` 返回字段、`topk_match`/`top1_match` 返回形状、`evaluate()` 断点续跑与 `tablellama` 去尾、空输入 `ZeroDivisionError`。
- 未联网、未调用真实模型或真实账号；桩模块只替代外部依赖，不改变脚本自身逻辑。

---

## 附录 A：全部函数签名（AST 自动提取，按文件与源码顺序）

### table_preprocess.py

| 行号 | 名称 | 完整签名 |
| --- | --- | --- |
| 24 | excel2tree | `excel2tree(file, pkl_dir=None, convert_pkl=True, json_dir: bool=None, convert_json=True, str_dir=None, convert_str=True, embedding_dir=None, convert_embedding=True, structured=False, log=False, vlm_cache=False)` |
| 115 | preprocess_one_pkl | `preprocess_one_pkl(file, json_dir=None, convert_json=True, str_dir=None, convert_str=True, embedding_dir=None, convert_embedding=True)` |
| 185 | process_excel_files | `process_excel_files(files, pkl_dir=None, convert_pkl=True, json_dir: bool=None, convert_json=True, str_dir=None, convert_str=True, embedding_dir=None, convert_embedding=True, structured=False, log=False, vlm_cache=False)` |
| 241 | process_pkl_files | `process_pkl_files(files, json_dir=None, convert_json=True, str_dir=None, convert_str=True, embedding_dir=None, convert_embedding=True, log=False, vlm_cache=False)` |
| 271 | multi_process_process_excels | `multi_process_process_excels(files, pkl_dir=None, convert_pkl=True, json_dir=None, convert_json=True, str_dir=None, convert_str=True, embedding_dir=None, convert_embedding=True, structured=False, log=False, vlm_cache=False, n=6)` |
| 308 | multi_process_process_pkls | `multi_process_process_pkls(files, json_dir=None, convert_json=True, str_dir=None, convert_str=True, embedding_dir=None, convert_embedding=True, n=6)` |
| 336 | main | `main()` |

### clean_cache.py

| 行号 | 名称 | 完整签名 |
| --- | --- | --- |
| 8 | clear_cache_folder | `clear_cache_folder(folder_path)` |
| 32 | main | `main()` |

### embedding.py

| 行号 | 名称 | 完整签名 |
| --- | --- | --- |
| 15 | average_pool | `average_pool(last_hidden_states: Tensor, attention_mask: Tensor)` |
| 20 | get_detailed_instruct | `get_detailed_instruct(task_description: str, query: str)` |
| 23 | find_topk_indices | `find_topk_indices(lst, k)` |
| 35 | EmbeddingModel.__init__ | `EmbeddingModel.__init__(self)` |
| 42 | EmbeddingModel.__new__ | `EmbeddingModel.__new__(cls, *args, **kwargs)` |
| 48 | EmbeddingModel.get_entity_embedding | `EmbeddingModel.get_entity_embedding(self, entity_list)` |
| 56 | EmbeddingModel.get_embedding_dict | `EmbeddingModel.get_embedding_dict(self, entity_list)` |
| 64 | EmbeddingModel.save_embedding_dict | `EmbeddingModel.save_embedding_dict(self, embedding_dict, output_file)` |
| 68 | EmbeddingModel.load_embedding_dict | `EmbeddingModel.load_embedding_dict(self, input_file)` |
| 80 | EmbeddingModel.split_embedding_dict | `EmbeddingModel.split_embedding_dict(self, embedding_dict)` |
| 91 | EmbeddingModel.one_to_many_semilarity | `EmbeddingModel.one_to_many_semilarity(self, value, value_list=None, embedding_cache_file=None)` |
| 114 | EmbeddingModel.topk_match | `EmbeddingModel.topk_match(self, entities: list, table: list=None, k=10, embedding_cache_file=None)` |
| 159 | EmbeddingModel.top1_match | `EmbeddingModel.top1_match(self, entities: list, table: list=None, embedding_cache_file=None)` |
| 253 | calculate_topk_similarity | `calculate_topk_similarity(query_vectors, target_vectors, topk=6)` |
| 412 | match_sub_table | `match_sub_table(entities: list, f_tree)` |
| 421 | flatten_nested_list | `flatten_nested_list(value)` |
| 431 | get_sub_json | `get_sub_json(values: list, json_dict: dict)` |
| 461 | demo | `demo()` |
| 493 | main | `main()` |
| 509 | main2 | `main2()` |
| 528 | main3 | `main3()` |

### gradio_app.py

| 行号 | 名称 | 完整签名 |
| --- | --- | --- |
| 22 | answer_question | `answer_question(qa_pair: dict, table_file: str, cache_dir: str, enable_query_decompose: bool=True, enable_emebdding: bool=True, log_dir: str=LOG_DIR)` |
| 74 | process_table_for_tree | `process_table_for_tree(file)` |
| 121 | process_question_only | `process_question_only(question)` |
| 157 | clear_all | `clear_all()` |
| 186 | create_interface | `create_interface()` |
| 309 | main | `main()` |

### ai_evaluate.py

| 行号 | 名称 | 完整签名 |
| --- | --- | --- |
| 18 | is_equal | `is_equal(a, b)` |
| 24 | calculate_meteor | `calculate_meteor(reference, hypothesis)` |
| 37 | calculate_rouge | `calculate_rouge(reference, hypothesis)` |
| 53 | calculate_bleu | `calculate_bleu(reference, hypothesis)` |
| 68 | evaluate | `evaluate(input_file, output_dir)` |

以上共 41 个函数/方法（其中 11 个无参数）、累计 110 个形参（不含 `self`/`cls`；同名参数在不同函数中分别计入），覆盖这 5 个文件的全部函数与方法，无遗漏。
