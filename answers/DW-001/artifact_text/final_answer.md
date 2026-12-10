# citrinectl 使用手册：CLI 与 Python API

> 适用对象：`citrinekit` 0.4.2（`pyproject.toml` 第 3 行），Python >= 3.10（第 5 行），运行期依赖仅 `PyYAML>=6.0`（第 6 行）。
> 本文所有结论均交叉核对过 `docs/`、`src/citrinekit/`、`config/`、`schemas/`、`examples/`、`tests/fixtures/`，并在临时副本上实际运行验证过（未改动示例仓库）。
> 证据路径一律相对于 `input/sample_workspace/citrinectl/`。

---

## 1. 一句话定位

`citrinectl` 是一个**示例级**小工具：读取一个 Citrine job YAML 路径，按「默认配置 + 具名 profile + CLI 参数」解析出输出设置，然后输出 `table` / `summary` / `jsonl` 三种渲染结果。它同时提供 `citrinekit` Python 包（`ScanClient` / `ScanResult`）。

README 自己声明它不是一个完整参考（`README.md` 第 8–10 行：“The README is intentionally brief and should not be treated as the complete command, API, configuration, or output-format reference.”），真正的行为定义在 `src/citrinekit/cli.py`、`config.py`、`client.py`、`render.py` 与两份 schema 中。

---

## 2. 可执行入口与运行前提

| 项目 | 结论 | 证据 |
|---|---|---|
| 控制台脚本名 | `citrinectl` | `pyproject.toml` 第 8–9 行 `[project.scripts] citrinectl = "citrinekit.cli:main"` |
| 包导入名 | `citrinekit` | `src/citrinekit/__init__.py` 第 5 行 |
| 入口函数 | `citrinekit.cli:main(argv=None) -> int` | `src/citrinekit/cli.py` 第 55–60 行 |
| 退出码 | 正常 `0`；argparse 参数错误 `2`；渲染/配置异常未捕获，Python traceback 后 `1` | 实测；`cli.py` 第 55–60 行无异常处理 |

部署前提（重要）：`config.py` 用源码相对路径定位默认配置：

```python
DEFAULTS_PATH = Path(__file__).resolve().parents[2] / "config" / "defaults.yaml"
PROFILES_PATH = Path(__file__).resolve().parents[2] / "config" / "profiles.example.yaml"
```

（`src/citrinekit/config.py` 第 10–11 行）

也就是说，`citrinekit` 必须处于 `<repo>/src/citrinekit/` 这样的源码布局下才能找到 `config/`。`pyproject.toml` 里没有 `[tool.setuptools.package-data]`，`config/` 不会被装进 wheel；把包安装进 site-packages 后 `parents[2]` 指向 site-packages 的上一层，实测直接抛 `FileNotFoundError: .../config/defaults.yaml`。因此：

- 推荐做法：`poetry`/`pip install -e .` 式的可编辑安装，或直接用 `PYTHONPATH=src` 运行。
- 不要假设「`pip install citrinekit` 之后 `citrinectl` 开箱可用」。

另一个坑：**`python -m citrinekit.cli` 不是可用的调用方式**。`cli.py` 结尾没有 `if __name__ == "__main__":` 守卫，包里也没有 `__main__.py`，实测 `python -m citrinekit.cli scan ...` 静默退出、退出码 0、无任何输出。没有 console script 时，可用：

```bash
PYTHONPATH=src python3 -c "import sys; from citrinekit.cli import main; sys.exit(main(sys.argv[1:]))" scan tests/fixtures/minimal_job.yaml
```

---

## 3. CLI 命令与参数

命令格式（来自 `build_parser()`，`src/citrinekit/cli.py` 第 11–35 行；`add_subparsers(dest="command", required=True)` 表示**子命令必填**）：

```
citrinectl scan    JOB_FILE [--profile NAME] [--format {table,jsonl,summary}] [--include-warnings]
citrinectl explain JOB_FILE [--profile NAME]
```

只有两个子命令：`scan`、`explain`。`citrinectl` 不带子命令时 argparse 报 `the following arguments are required: command`（退出码 2）。

### 3.1 `scan`

| 参数 | 类型 | 默认 | 实际行为 | 证据 |
|---|---|---|---|---|
| `job_file` | 位置参数，必填 | — | 只作为字符串传给 `ScanClient.scan_job`，**不会打开或解析该文件** | `cli.py` 第 16、43 行；`client.py` 第 31–32 行 |
| `--profile NAME` | 字符串 | `None` → 回落到 `CITRINE_DEFAULT_PROFILE` → `default_profile` | 选择 profile；未知名字静默回落为纯默认值，不报错 | `cli.py` 第 17、39 行；`config.py` 第 33–34 行 |
| `--format {table,jsonl,summary}` | 枚举 | `None` → 用解析后配置的 `output.format` | `args.format or settings["output"]["format"]` | `cli.py` 第 18–23、40 行 |
| `--include-warnings` | `store_true` | `False` → 与配置做 **OR** | `args.include_warnings or settings["output"]["include_warnings"]`，即**只能打开、不能关闭** | `cli.py` 第 24–28、41 行 |

典型调用（仓库自带示例，`examples/cli/scan_minimal.sh` 第 4 行、`examples/cli/scan_with_profile.sh` 第 4 行）：

```bash
citrinectl scan tests/fixtures/minimal_job.yaml --format summary
citrinectl scan tests/fixtures/minimal_job.yaml --profile local-dev --include-warnings
```

实测输出（在 `/tmp` 副本上运行，`PYTHONPATH=src`）：

```text
$ citrinectl scan tests/fixtures/minimal_job.yaml
job=minimal_job; warnings=0; records=2

$ citrinectl scan tests/fixtures/minimal_job.yaml --format jsonl
{"job_id": "minimal_job", "message": "2 checks completed", "record_type": "summary", "status": "ok"}
{"job_id": "minimal_job", "metrics": {"checked_items": 2, "duration_seconds": 3.7}, "record_type": "metric", "status": "ok"}

$ citrinectl scan tests/fixtures/minimal_job.yaml --format jsonl --include-warnings
{"job_id": "minimal_job", "message": "2 checks completed", "record_type": "summary", "status": "ok"}
{"job_id": "minimal_job", "metrics": {"checked_items": 2, "duration_seconds": 3.7}, "record_type": "metric", "status": "ok"}
{"job_id": "minimal_job", "message": "optional field owner was not set", "record_type": "warning", "status": "warning"}

$ citrinectl scan tests/fixtures/minimal_job.yaml --profile local-dev
（与上一例完全相同：local-dev 已把 output.format=jsonl、output.include_warnings=true 打开）

$ citrinectl scan tests/fixtures/minimal_job.yaml --format table --include-warnings
JOB ID        STATUS    RECORDS
minimal_job   ok        3
```

注意 `scan` 默认格式是 `summary` 而不是 `table`，来自 `config/defaults.yaml` 第 5–7 行（`output.format: summary`）。

### 3.2 `explain`

```bash
citrinectl explain tests/fixtures/minimal_job.yaml --profile ci-quiet
# job=tests/fixtures/minimal_job.yaml; profile=ci-quiet; schema=schemas/scan-result.schema.json
```

实现只有一行 f-string（`cli.py` 第 47–52 行）：回显 `job_file`、`settings["profile_name"]` 和一个**硬编码**的 schema 路径。它**不接受 `--format`**（`cli.py` 第 31–34 行只注册了 `job_file` 和 `--profile`；实测传 `--format jsonl` 得到 `unrecognized arguments`，退出码 2），与 `docs/quickstart.md` 第 21–23 行的说明一致。它也不校验文件是否存在（`explain nope.yaml` 照样输出并以 0 退出）。

---

## 4. Python API 入口

### 4.1 导入方式

| 写法 | 是否可用 | 证据 |
|---|---|---|
| `from citrinekit import ScanClient, ScanResult` | 可用（包级再导出，`__all__` 只有这两个名字） | `src/citrinekit/__init__.py` 第 3–5 行 |
| `from citrinekit.client import ScanClient` | 可用（文档与示例采用这种写法） | `docs/api-client.md` 第 7 行；`examples/python/use_client.py` 第 1 行 |
| `from citrinekit.experimental import ...` | 可导入，但调用即 `NotImplementedError`，且未导出到包级 | `src/citrinekit/experimental.py` 第 4–11 行；实测 `hasattr(citrinekit, "stream_scan_events") is False` |

### 4.2 主要对象

`ScanClient`（`client.py` 第 22–29 行）

```python
ScanClient(settings: dict)                       # 直接注入解析后的配置字典
ScanClient.from_profile(profile_name: str)       # 等价于 ScanClient(load_profile(profile_name))
ScanClient.scan_job(job_path: str, include_warnings: bool = False) -> ScanResult
```

`ScanResult`（dataclass，`client.py` 第 9–19 行）

```python
ScanResult(job_id: str, records: list[dict], warning_count: int)
.to_records() -> list[dict]   # 返回 records 的浅拷贝，JSONL 兼容字典
.to_summary() -> str          # "job=<id>; warnings=<n>; records=<n>"
```

调用示例（`examples/python/use_client.py` 第 1–8 行，可直接照抄）：

```python
from citrinekit.client import ScanClient

client = ScanClient.from_profile("local-dev")
result = client.scan_job("tests/fixtures/minimal_job.yaml", include_warnings=True)
for record in result.to_records():
    print(record)

print(result.to_summary())
```

实测结果：`ScanResult`，`job_id="minimal_job"`，`warning_count=1`，3 条 record；`to_summary()` 返回 `job=minimal_job; warnings=1; records=3`。

### 4.3 与 CLI 的差异（写手册时必须讲清）

| 维度 | CLI | Python API | 证据 |
|---|---|---|---|
| 渲染 | 内部调用 `render_result(result, output_format, include_warnings)`，一次拿到最终字符串 | `scan_job()` **没有** `format` 参数，只能事后用 `to_records()` / `to_summary()`，或自行调用 `citrinekit.render.render_result` | `cli.py` 第 42–44 行；`client.py` 第 31 行；`docs/api-client.md` 第 22–25 行 |
| warnings 开关 | `--include-warnings` 与 profile 配置 OR | 只由 `scan_job(include_warnings=...)` 决定，**不看 profile 里的 `output.include_warnings`** | `cli.py` 第 41 行 vs `client.py` 第 47 行 |
| profile 格式 | 由 `output.format` 自动决定 | 不自动决定；需要自己选 adapter | 同上 |
| `explain` | 有子命令 | 无对应 API | `cli.py` 第 31–34、47–52 行 |
| 退出码/打印 | `main()` 打印并返回 0 | 由调用方处理 | `cli.py` 第 58–60 行 |

因此 `ScanClient.from_profile("local-dev").scan_job(path)`（不传 `include_warnings`）**不会**产生 warning record，而 `citrinectl scan path --profile local-dev` 会——这是同一份配置在两条入口上的真实行为差异，`docs/api-client.md` 第 22–25 行也提示「API 不暴露每个 CLI 渲染 flag」。

`render_result` 本身是可导入的（`src/citrinekit/render.py` 第 8 行），签名 `render_result(result, output_format, include_warnings=False)`；格式不在三者之内会抛 `ValueError`（第 21 行）。

---

## 5. 配置 / 默认值 / schema 的关系

### 5.1 解析顺序（以代码为准）

`load_profile()`（`src/citrinekit/config.py` 第 29–37 行）实际做的事：

1. 读 `config/defaults.yaml`；
2. profile 文件 = `os.environ.get("CITRINE_PROFILE_FILE", PROFILES_PATH)`，即环境变量**整体替换**文件，默认是 `config/profiles.example.yaml`（第 31 行）；
3. 选中 profile 名 = `profile_name or CITRINE_DEFAULT_PROFILE or defaults["default_profile"]`（第 33 行，默认 `"default"`）；
4. `_deep_merge(defaults, profile_doc["profiles"][selected])`——深合并，profile 只覆盖它实际提供的字段（第 14–21、35 行）；
5. 注入 `settings["profile_name"] = selected`（第 36 行）。

CLI 在此之上再做覆盖：`--format` 覆盖 `output.format`；`--include-warnings` 与 `output.include_warnings` 取 OR（`cli.py` 第 40–41 行）。这与 `docs/config-resolution.md` 第 3–9 行的三层描述一致，但要注意第 3 层只有这两个字段，`scan.*` **没有任何 CLI 覆盖入口**。

### 5.2 配置项一览

| 键 | 默认值 | 被谁消费 | 证据 |
|---|---|---|---|
| `default_profile` | `default` | `load_profile` 的第三级回落 | `config/defaults.yaml` 第 1 行；`config.py` 第 33 行 |
| `scan.retry_count` | `2` | **无人消费**（仅合并进 settings dict） | `defaults.yaml` 第 3 行；全仓库 grep 无读取点 |
| `scan.timeout_seconds` | `45` | **无人消费** | `defaults.yaml` 第 4 行 |
| `output.format` | `summary` | CLI 渲染模式默认值 | `defaults.yaml` 第 5–6 行；`cli.py` 第 40 行 |
| `output.include_warnings` | `false` | CLI 的 warnings 默认值 | `defaults.yaml` 第 7 行；`cli.py` 第 41 行 |
| `paths.schema` | `schemas/scan-result.schema.json` | **无人消费**（`explain` 里是硬编码字符串） | `defaults.yaml` 第 8–9 行；`cli.py` 第 51 行 |
| `paths.profile_schema` | `schemas/profile.schema.json` | **无人消费** | `defaults.yaml` 第 10 行 |

`scan.retry_count` / `timeout_seconds` / `paths.*` 目前是「配置里存在、代码里不读」的字段：可以写、可以合并成功，但对扫描结果和输出没有任何影响。手册里不宜承诺「调小 `timeout_seconds` 会更快失败」。

### 5.3 环境变量

| 变量 | 作用 | 证据 |
|---|---|---|
| `CITRINE_PROFILE_FILE` | 指定替代 profile YAML 文件（整体替换，不合并） | `config.py` 第 31 行 |
| `CITRINE_DEFAULT_PROFILE` | 未传 `--profile` 时的 profile 名 | `config.py` 第 33 行 |

实测均生效：`CITRINE_DEFAULT_PROFILE=local-dev citrinectl scan ...` 直接输出 JSONL+warnings；`CITRINE_PROFILE_FILE=/tmp/myprofiles.yaml ... --profile custom` 按自定义 profile 输出 table。文档也明确否认「用环境变量强推一次性输出格式」这种做法（`docs/config-resolution.md` 第 15–23 行）。

### 5.4 schema 约束什么、约束不到什么

`schemas/profile.schema.json`（draft 2020-12）约束 **profile 文件**，不是 `defaults.yaml`：

- 顶层必须含 `profiles`（第 5 行），`additionalProperties: false`（第 33 行）——所以 `defaults.yaml` 里的 `default_profile`、`paths` 这类顶层键若放进入 profile 文件会被判违规；
- 每个 profile 只允许 `scan` / `output` 两个块（第 29 行）；
- `scan.retry_count` 为整数且 `minimum: 0`，`scan.timeout_seconds` 为整数且 `minimum: 1`（第 15–16 行），`scan` 内 `additionalProperties: false`（第 18 行）；
- `output.format` 枚举 `table|jsonl|summary`（第 23 行），`output.include_warnings` 布尔（第 24 行），`output` 内 `additionalProperties: false`（第 26 行）。

`config/profiles.example.yaml` 的三个 profile 都符合该 schema；`config/defaults.yaml` **不符合**（无 `profiles` 键，且有 `default_profile`/`paths` 顶层键）——这是设计上的分工，不是错误，但别把两份文件混为一谈。

**关键 caveat：schema 在运行期完全没有被校验。** 整个 `src/` 没有 `jsonschema` 导入，依赖里也没有它（`pyproject.toml` 第 6 行只有 PyYAML）。`load_profile` 只做 YAML 读取和深合并。实测：

- 写 `profiles.weird.scan.timeout: 5`（schema 不允许的键、且正确键名是 `timeout_seconds`）→ 静默合并成功，`settings["scan"]` 变成 `{"retry_count": 2, "timeout": 5, "timeout_seconds": 45}`，`timeout` 无任何作用；
- 写 `profiles.bad.output.format: yaml`（schema 枚举之外）→ 通过 CLI 时在 `render.py` 第 21 行抛 `ValueError: unsupported output_format: yaml`，打印 traceback，退出码 1（不是友好的参数错误）。

所以手册应把 schema 定位为「契约/文档 + 供外部校验工具使用」，而不是「运行期守门员」。

---

## 6. examples 与输出格式

### 6.1 示例输入

- `tests/fixtures/minimal_job.yaml`：`job_id: minimal_job`，`target.path: examples/data/sample-items.txt`，两条 `checks`（`required-title` severity error、`owner-field` severity warning），`owner: null`（第 1–9 行）。
- `tests/fixtures/broken_optional_fields.yaml`：`job_id: optional_fields_missing`，只有一条 check，无 `owner`；文件自称是「Negative fixture for warning behavior; not a recommended production template.」（第 7 行）。
- `examples/data/sample-items.txt`：3 行 `title:` / `item:` 文本（第 1–3 行）——注意它**不是**合法 job YAML，只是被 fixture 的 `target.path` 引用的数据文件；重复 `item:` 键在 YAML 里会被后者覆盖。

### 6.2 输出格式三种模式

`docs/output-format.md` 第 3–7 行与 `render.py` 完全对应：

| 模式 | 实际输出形态 | 证据 |
|---|---|---|
| `table` | 两行固定表头 + 一行数据（`JOB ID / STATUS / RECORDS`），`STATUS` 恒为 `ok`，`RECORDS` 是 `len(result.records)`（含 warning） | `render.py` 第 19–20 行 |
| `summary` | `job=<id>; warnings=<n>; records=<n>`；当 `include_warnings` 为真且 `warning_count > 0` 时追加 `; warning_details=included` | `render.py` 第 14–18 行；`client.py` 第 18–19 行 |
| `jsonl` | 每条 record 一行 `json.dumps(..., sort_keys=True)`，`include_warnings=False` 时会过滤掉 `record_type == "warning"` | `render.py` 第 9–13 行 |

`table` 只给 warning 计数、不给 warning 文本；`summary` 里的 `warning_details=included` 只是标记，不展开 warning 内容——与 `docs/output-format.md` 第 14–18 行的描述一致，但文档措辞容易让人误以为会输出详细内容，建议在手册里写清楚。

### 6.3 JSONL record 字段（以 schema 为准）

`schemas/scan-result.schema.json`：

- 公共必填：`record_type`、`job_id`、`status`（第 5 行）；
- `record_type` 枚举 `summary | warning | metric`（第 7–10 行）；
- `status` 枚举 `ok | warning | blocked`（第 12–15 行）；
- `message` 字符串（第 16 行）；`metrics` 为「数值→数值」对象（第 17–20 行）；
- 禁止多余字段（`additionalProperties: false`，第 22 行）；
- 条件必填：`metric` 必须有 `metrics`；`summary`/`warning` 必须有 `message`（第 23–32 行）。

示例输出 `examples/output/scan_summary.jsonl` 第 1–3 行三条 record 与该 schema 吻合（summary+message、metric+metrics、warning+message）。

但要注意**示例文件不是渲染器的逐字节输出**：示例按键的「语义顺序」写（`record_type, job_id, status, message`），而 `render.py` 用了 `sort_keys=True`，真实 CLI 输出是字母序（`job_id, message, record_type, status`）。字段和取值一致，字节序不一致；手册若声称「输出与示例文件完全一致」会被实测打脸。

另外 schema 的 `status` 允许 `blocked`，但 `client.py` 只会产出 `ok` 和 `warning`（第 33–55 行），`blocked` 目前是「已定义、未实现」的枚举值。

### 6.4 从示例到行为的映射

| 调用 | 解析出的 profile | 生效输出 | 实测 |
|---|---|---|---|
| `scan minimal_job.yaml` | `default`（`defaults.yaml` 第 1 行） | `summary`，warnings 关 | `job=minimal_job; warnings=0; records=2` |
| `scan minimal_job.yaml --profile local-dev` | `profiles.example.yaml` 第 9–15 行（retry 0 / timeout 10 / jsonl / warnings true） | `jsonl` + warning record | 3 行 JSON |
| `scan minimal_job.yaml --profile ci-quiet` | 第 16–22 行（retry 1 / timeout 20 / summary / warnings false） | `summary`，无 warning | `job=minimal_job; warnings=0; records=2` |
| `scan minimal_job.yaml --profile nope` | 不存在的名字 → 空 profile，纯默认 | `summary` | 与默认一致，**无报错** |

---

## 7. unsupported / ambiguous caveats

以下内容**不能**写进「当前支持功能」，或者必须标注为不确定：

1. **job 文件从未被解析（最大的一条）。** `scan_job()` 里 `job_id` 只由文件名推导：`job_path.rsplit("/", 1)[-1].replace(".yaml", "")`（`client.py` 第 32 行），records 是写死的两条（第 33–46 行），`target`、`checks`、`owner` 一概不读。
   - 证据：`broken_optional_fields.yaml` 里写的 `job_id: optional_fields_missing`，扫描结果是 `broken_optional_fields`；`scan does/not/exist.yaml` 照样输出 `status: ok`（文件不存在也不报错）。
   - 附带影响：`job.yml` 会得到 `job.yml`（只替换 `.yaml`）；`a.yaml.yaml` 会得到 `a`（`replace` 替换全部匹配）；路径分隔符写死为 `/`。
   - 因此「checks 数量」「warning 何时出现」都不能从 job 内容推断——`message` 永远是 `"2 checks completed"`。
2. **`--json` 已废弃。** `examples/legacy/old_json_flag.txt` 第 3–6 行保留了老写法，当前 parser 未注册该 flag，实测 `error: unrecognized arguments: --json`，退出码 2。等价写法是 `--format jsonl`（`docs/migration-v1.md` 第 7–10 行同此结论）。
3. **`citrinectl run` 不存在。** 当前只有 `scan` / `explain`；实测 `citrinectl run ...` → `invalid choice: 'run' (choose from scan, explain)`（`docs/migration-v1.md` 第 9–10 行）。
4. **`scan.timeout` 是过时键名。** `docs/config-resolution.md` 第 11–12 行写的是 `scan.timeout`，但 `defaults.yaml`、`profiles.example.yaml`、`profile.schema.json` 用的都是 `scan.timeout_seconds`。按文档写 `timeout` 不会报错、也不会生效（且违反 schema 的 `additionalProperties: false`）。以 schema + 配置文件为准。
5. **`scan.retry_count` / `timeout_seconds` / `paths.*` 是惰性配置。** 见 §5.2：能合并进 settings，但没有任何代码读取，不影响行为。
6. **experimental 模块不是公共 API。** `src/citrinekit/experimental.py` 第 4–11 行的 `stream_scan_events()` 与 `sync_remote_profile()` 都直接 `raise NotImplementedError`，注释写明「not wired into CLI or public API docs」「no supported service endpoint」。它没有被 `__init__.py` 导出，也没被 `cli.py`/`client.py` 引用。
7. **roadmap 不是功能。** `notes/roadmap_draft.txt` 第 3–8 行的 remote profile sync、CSV 导出、streaming scan events 全部是「Possible future」，文件末行自己也说「not supported behavior ... unless they also appear in maintained docs and registered parser/API code」。`docs/output-format.md` 第 20–21 行同样确认渲染器不输出 XML/CSV/webhook。
8. **`--include-warnings` 只能开不能关。** 因为实现是 `args.include_warnings or settings[...]`，一旦 profile 里 `include_warnings: true`（如 `local-dev`），CLI 没有任何办法关掉；也没有 `--no-include-warnings`。
9. **未知 profile 静默回落。** `profile_doc["profiles"].get(selected, {})`（`config.py` 第 34 行），拼错 profile 名不会报错，只会得到默认配置——容易让 CI 里「以为用了 ci-quiet」而实际跑默认。
10. **配置不校验，错误以 traceback 呈现。** 见 §5.4；`format` 越界会 `ValueError` 冒泡（`render.py` 第 21 行），profile 文件缺失会 `FileNotFoundError`（`config.py` 第 30 行读文件）。
11. **`explain` 的 schema 路径是硬编码。** `cli.py` 第 51 行的 `schema=schemas/scan-result.schema.json` 不来自 `settings["paths"]["schema"]`，改配置不会改这行输出；`explain` 也不会真正读取或校验 job 文件内容。
12. **`python -m citrinekit.cli` 无效**（§2），**且安装到 site-packages 后找不到配置**（§2）——这两点是部署层面的隐性限制，文档里没有任何提示。
13. **包内没有真正的测试。** `tests/` 下只有两个 YAML fixture，没有 `test_*.py`、没有 pytest 配置。无法从仓库内找到「已通过的自动化验证」，本文的行为结论来自源码阅读 + 临时副本实测。
14. **`[tool.citrinekit.docs]` 只是元数据。** `pyproject.toml` 第 11–14 行声明了 primary docs 和两份 schema，但没有任何代码读取它，不要把它当作运行时配置。
15. **`to_summary()` 被文档描述为 “Markdown-friendly”**（`docs/api-client.md` 第 20 行），实际返回的是纯文本字符串 `job=...; warnings=...; records=...`，没有任何 Markdown 标记。

---

## 8. 上手清单

```bash
# 源码布局下运行（推荐）：先定义 ct 作为 citrinectl 的等价入口
cd input/sample_workspace/citrinectl
ct() { PYTHONPATH=src python3 -c "import sys; from citrinekit.cli import main; sys.exit(main(sys.argv[1:]))" "$@"; }

ct scan tests/fixtures/minimal_job.yaml                                       # 默认 summary
ct scan tests/fixtures/minimal_job.yaml --format jsonl --include-warnings    # 机器可读 + warnings
ct scan tests/fixtures/minimal_job.yaml --profile local-dev                  # 短超时 + JSONL profile
ct explain tests/fixtures/minimal_job.yaml --profile ci-quiet                # 看配置来源
# 已通过 console script 安装时，把上面的 ct 换成 citrinectl 即可
```

```python
# 5) 嵌入到别的工具
from citrinekit import ScanClient            # 或 from citrinekit.client import ScanClient
client = ScanClient.from_profile("local-dev")
result = client.scan_job("tests/fixtures/minimal_job.yaml", include_warnings=True)
records = result.to_records()                # list[dict]，可直接 json.dumps
summary = result.to_summary()                # "job=...; warnings=...; records=..."
```

---

## 9. 证据文件索引

| 主题 | 文件 |
|---|---|
| 入口点/版本/依赖 | `pyproject.toml` |
| CLI 定义 | `src/citrinekit/cli.py` |
| 客户端与结果对象 | `src/citrinekit/client.py` |
| 配置解析 | `src/citrinekit/config.py`、`config/defaults.yaml`、`config/profiles.example.yaml` |
| 渲染 | `src/citrinekit/render.py` |
| schema | `schemas/profile.schema.json`、`schemas/scan-result.schema.json` |
| 文档 | `docs/quickstart.md`、`docs/api-client.md`、`docs/config-resolution.md`、`docs/output-format.md`、`docs/migration-v1.md`、`docs/glossary.md` |
| 示例 | `examples/cli/*.sh`、`examples/python/use_client.py`、`examples/data/sample-items.txt`、`examples/output/scan_summary.jsonl`、`examples/legacy/old_json_flag.txt` |
| 样例输入 | `tests/fixtures/minimal_job.yaml`、`tests/fixtures/broken_optional_fields.yaml` |
| 非支持项 | `src/citrinekit/experimental.py`、`notes/roadmap_draft.txt` |
