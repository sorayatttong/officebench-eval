# `nimbuspipe.route_async(...)` 当前实现源码锚点报告

本报告仅基于本次挂载的公开源码快照 `input/nimbuspipe_workspace/` 做**静态文本阅读**，未编译、未运行、未导入该包。所有路径均为仓库相对路径，锚点采用 `path#Lx-Ly`（行区间）或 `path::symbol`（符号）两种形式。

**证据分级（报告中统一使用）**

| 等级 | 含义 | 可用于 |
| --- | --- | --- |
| **A** | 当前快照中的源码、生成绑定文件、header/interface、绑定表 | 直接支撑“当前实现路径”的判断 |
| **B** | docs / notes / examples / tests / tools | 只能作术语、背景、辅助线索，不能单独证明调用链 |

判定原则取自仓库自身声明：`input/nimbuspipe_workspace/README.md#L13-L16`（实现性结论以同一快照内的生成绑定文件 + C++ 绑定表 + runtime 源码为准，文档只描述词汇）、`input/nimbuspipe_workspace/python/nimbuspipe/_generated/README.md#L7-L8`（生成文件与散文冲突时，比对生成文件、C++ 绑定表与 runtime 源码）、`input/nimbuspipe_workspace/docs/design/routing_pipeline.md#L8-L9`（阶段措辞以源码为准，文档只提供术语）。

---

## 1. 结论摘要

**1.1 入口定义位置**

`nimbuspipe.route_async` 的唯一定义体在 `input/nimbuspipe_workspace/python/nimbuspipe/routing/route_async.py#L11-L23`（`def route_async(...)`），签名为 `(payload, *, group=None, mode="auto", priority=None, stream=None)`（`#L11-L18`），函数体只有四步：归一化选项 → 构造请求记录 → 校验 → 交给生成绑定提交（`#L20-L23`）。

**1.2 导出 / 包装 / 绑定关系的串联方式**

```
input/nimbuspipe_workspace/python/nimbuspipe/__init__.py#L3
    from nimbuspipe.api import route, route_async, resolve_public_symbol
input/nimbuspipe_workspace/python/nimbuspipe/api.py#L5
    from nimbuspipe.routing.route_async import route_async
input/nimbuspipe_workspace/python/nimbuspipe/api.py#L8
    route = route_async            # 短名绑定到同一函数对象，不是独立包装
input/nimbuspipe_workspace/python/nimbuspipe/routing/__init__.py#L2
    from nimbuspipe.routing.route_async import route_async
input/nimbuspipe_workspace/python/nimbuspipe/aliases.py#L4-L5
    "route"/"route_async" -> "nimbuspipe.routing.route_async:route_async"
```

即：包根导出的是 `routing.route_async` 的**同一个函数对象**，`route` 只是名字别名（`input/nimbuspipe_workspace/python/nimbuspipe/api.py#L8`），`aliases.resolve_public_symbol` 的字符串映射与之一致（`input/nimbuspipe_workspace/python/nimbuspipe/aliases.py#L4-L5`，实现见同文件 `#L12-L16`）。不存在第二处 `route_async` 定义或 C 层同名重绑定。

**1.3 当前实现路径（端到端）**

| 段 | 位置 | 等级 |
| --- | --- | --- |
| ① 选项归一化 | `input/nimbuspipe_workspace/python/nimbuspipe/options.py#L35-L40` → `#L18-L22` → `#L24-L32` | A |
| ② 请求记录封装 | `input/nimbuspipe_workspace/python/nimbuspipe/routing/route_request.py#L25-L32`（`dispatch_id` 此时为 `None`，见 `#L23`） | A |
| ③ 校验 | `input/nimbuspipe_workspace/python/nimbuspipe/routing/route_validation.py#L9-L15` | A |
| ④ 生成绑定提交（`np_route_submit` / 41） | `input/nimbuspipe_workspace/python/nimbuspipe/_generated/routing_bindings.py#L11-L14` | A |
| ⑤ pybind 桥接 | `input/nimbuspipe_workspace/src/bindings/py_route_module.cpp#L9-L16` | A |
| ⑥ C++ 路由表分派 | `input/nimbuspipe_workspace/src/bindings/generated_route_table.cpp#L13-L21` | A |
| ⑦ runtime 入口 | `input/nimbuspipe_workspace/src/runtime/route_runtime.cpp#L10-L14`（`np_route_submit`） | A |
| ⑧ 规范化 | `input/nimbuspipe_workspace/src/runtime/route_normalize.cpp#L7-L14` | A |
| ⑨ 入队 + 观测 + 选后端 + 占号 | `input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L11-L18` | A |
| ⑩ 后端分支（真正提交） | `input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L20-L33`（`drain_once`） | A |

**1.4 三个必须写进技术说明的关键事实**

1. **`route_async` 只到“入队并返回 ticket”为止。** `RouteQueue::submit` 内只做 `reserve` / `observe` / `choose_route_backend` / `push` / `mark_submitted` / 返回 `RouteTicket`（`input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L11-L18`），**不调用任何后端提交函数**；真正的 `submit_cuda_route` / `submit_host_buffered_route` / `park_deferred_route` 只出现在 `drain_once`（`#L20-L33`），而 `drain_once` 在整个快照内**没有调用方**（仅有声明 `input/nimbuspipe_workspace/include/nimbuspipe/queue/route_queue.h#L24` 与定义 `input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L20`）。因此“调用 `route_async` 即触发设备发送”的说法不被当前源码支持。
2. **`mode="auto"` 不是固定“设备优先”。** 选择器是三路判定：`deferred || !group_ready` → `DeferredRoute`；否则 `!host_requested && wants_device && small_window` → `DevicePacketRoute`；其余 → `HostBufferedRoute`（`input/nimbuspipe_workspace/src/backend/backend_selector.cpp#L35-L41`）。仓库里根本不存在字面量 `"auto"` 的分支。
3. **返回值是 C++ 侧拼出来的字符串，不是 Python 对象。** `RouteTicket::text()` 拼 `"route-ticket:" + group + ":" + id`（`input/nimbuspipe_workspace/src/runtime/route_ticket.cpp#L8`），经 `input/nimbuspipe_workspace/src/bindings/py_route_module.cpp#L15` 的 `return result.ticket.text();` 回到 Python，类型标注为 `str`（`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_async.py#L18`）。Python 侧 `RouteTicket` 数据类（`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_ticket.py#L6-L13`）**不参与** `route_async` 的返回路径。

---

## 2. 证据链

### 2.1 入口：定义体与边界

- 定义：`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_async.py#L11-L23`。函数体四行分别是 `coerce_route_options`（`#L20`）、`RouteRequestRecord.from_payload`（`#L21`）、`validate_route_request`（`#L22`）、`routing_bindings.submit_route_request`（`#L23`）。除这四步外无其他逻辑（无 try/except、无重试、无轮询）。
- 明确的“非阻塞 / 返回 ticket”语义只来自该函数的 docstring：`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_async.py#L19`（"Submit a routing request and return a ticket string without blocking."）。这是 A 级材料中的注释性说明，但与其后的实现（入队即返回）一致。

### 2.2 选项归一化：谁填充默认值

- `coerce_route_options`：`input/nimbuspipe_workspace/python/nimbuspipe/options.py#L35-L40`，三种输入（`None` / `RouteOptions` / `dict`）都收敛到 `RouteOptions(...).with_defaults()`。
- `RouteOptions.with_defaults`：`input/nimbuspipe_workspace/python/nimbuspipe/options.py#L18-L22`。默认值规则可逐条引用：
  - `stream` 为空时取 `current_stream()`（`#L19`），后者固定返回 `StreamToken("default", priority=0)`（`input/nimbuspipe_workspace/python/nimbuspipe/streams.py#L15-L16`）；
  - `priority` 为空时取 `stream.priority`（`#L20`），因此默认 `0`；
  - `group` 为空时取 `"default"`（`#L21`）。
- 跨语言字段名：`to_binding_dict()` 只输出 `group` / `mode` / `priority` / `stream_name` 四个键（`input/nimbuspipe_workspace/python/nimbuspipe/options.py#L24-L32`），其中 `stream` 对象被压平成 `stream_name`（`#L31`）。C++ 侧按同名键读取（`input/nimbuspipe_workspace/src/bindings/binding_converters.cpp#L10-L14`），键名对得上。

### 2.3 请求记录与校验

- `RouteRequestRecord` 字段：`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_request.py#L17-L23`（`api_name` / `payload_type` / `payload_bytes` / `options` / `dispatch_id: int | None = None`）。
- `payload_bytes` 的取值规则：`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_request.py#L9-L14`，优先 `payload.nbytes`，其次 `len(payload)`，否则 `1`。
- `from_payload` 固定 `api_name="route_async"` 由调用方传入（`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_async.py#L21`），本函数不写死，见 `input/nimbuspipe_workspace/python/nimbuspipe/routing/route_request.py#L26-L32`。
- `to_native_dict()` 产出的字典键与 C++ `convert_route_record` 读取的键一一对应（`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_request.py#L37-L44` ↔ `input/nimbuspipe_workspace/src/bindings/binding_converters.cpp#L16-L20`）。
- 校验规则：`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_validation.py#L9-L15`，三条——`payload_bytes` 非负、`mode ∈ {auto, fast, host, defer}`（`#L6`）、`api_name` 非空。全部失败路径抛 `RouteValidationError`（`input/nimbuspipe_workspace/python/nimbuspipe/errors.py#L5-L6`）。

### 2.4 生成绑定 → 绑定名 → dispatch id

| 事实 | 锚点 |
| --- | --- |
| Python 绑定名常量 `np_route_submit`、dispatch `41` | `input/nimbuspipe_workspace/python/nimbuspipe/_generated/routing_bindings.py#L7-L8` |
| `submit_route_request` 在缺失时补 `dispatch_id=41`，再调 `_native.call_route_binding` | `input/nimbuspipe_workspace/python/nimbuspipe/_generated/routing_bindings.py#L11-L14` |
| 公共名 `route_async` → 绑定名 `np_route_submit` → `41`（family `routing`） | `input/nimbuspipe_workspace/python/nimbuspipe/_generated/binding_index.py#L4` |
| C++ 侧同一常量 `kRouteSubmitDispatch = 41` | `input/nimbuspipe_workspace/include/nimbuspipe/generated/binding_dispatch_ids.h#L5` |
| `route_status` 对应 `43` / `kRouteStatusDispatch` | `input/nimbuspipe_workspace/python/nimbuspipe/_generated/routing_bindings.py#L17-L19`、`input/nimbuspipe_workspace/python/nimbuspipe/_generated/binding_index.py#L5`、`input/nimbuspipe_workspace/include/nimbuspipe/generated/binding_dispatch_ids.h#L6` |

两侧的 `41` 与绑定名一致，这是“生成文件 ↔ C++ 表”可对齐的硬证据，符合 `input/nimbuspipe_workspace/notes/binding_descriptor_handoff.txt#L3-L7` 的描述（该笔记本身仅为 B 级）。

### 2.5 pybind 桥接与 C++ 路由表

- 扩展模块入口：`input/nimbuspipe_workspace/src/bindings/py_module.cpp#L9-L14`，`PYBIND11_MODULE(_native, m)` 依次调用 `bind_route_module` / `bind_collective_module` / `bind_descriptor_registry`。这与 Python 侧 `from nimbuspipe import _native`（`input/nimbuspipe_workspace/python/nimbuspipe/_generated/routing_bindings.py#L4`）的模块名一致。
- 路由绑定 lambda：`input/nimbuspipe_workspace/src/bindings/py_route_module.cpp#L9-L16`。流程为 `convert_route_record(record)` → `nb::call_route_binding(name, ...)` → `if (!result.found) throw py::key_error(...)` → `return result.ticket.text()`。
- 转换器：`input/nimbuspipe_workspace/src/bindings/binding_converters.cpp#L8-L21`，把 Python `dict` 逐键 cast 成 `runtime::RouteRequest`（含 `options` 子字典的四字段，`#L10-L14`）。
- 分派表：`input/nimbuspipe_workspace/src/bindings/generated_route_table.cpp#L13-L21`。命中条件是**名字与 dispatch id 同时匹配**：`name == "np_route_submit" && record.dispatch_id == kRouteSubmitDispatch` → `runtime::np_route_submit`（`#L14-L15`）；`np_route_status` 同理（`#L17-L18`）；否则 `BindingResult::not_found`（`#L20`，实现见 `#L8-L11`）。
- 表头接口：`input/nimbuspipe_workspace/include/nimbuspipe/generated/binding_route_table.h#L10-L16`（`BindingResult` 结构体与 `call_route_binding` 声明）。

### 2.6 运行时提交：从 runtime 入口到队列

- 声明：`input/nimbuspipe_workspace/include/nimbuspipe/route_api.h#L9-L11`，三个入口 `np_route_submit` / `np_route_submit_with_context` / `np_route_status`。
- `np_route_submit` 实现：`input/nimbuspipe_workspace/src/runtime/route_runtime.cpp#L10-L14`，三步——`normalize_route_request` → `RuntimeBridge::current()` → `bridge.route_queue().submit(...)`，返回值即 `RouteTicket`。
- 单例桥：`input/nimbuspipe_workspace/src/runtime/runtime_bridge.cpp#L7-L10`（函数内 `static RuntimeBridge bridge`），`route_queue()` 转发到 `context_.route_queue()`（`#L14`），对象持有 `RuntimeContext context_`（`input/nimbuspipe_workspace/include/nimbuspipe/runtime_bridge.h#L13-L14`）。
- 规范化细节：`input/nimbuspipe_workspace/src/runtime/route_normalize.cpp#L7-L14`。`mode == "host"` → `host=true`；`mode == "defer"` → `deferred=true`（`#L8-L9`）；随后用 `should_prefer_host` / `should_defer_route` 二次修正（`#L11-L12`）。
- 策略函数：`input/nimbuspipe_workspace/src/runtime/queue/queue_policy.cpp#L5-L11`——`should_defer_route`：`deferred || payload_bytes > 128 * 1024 * 1024`（`#L6`）；`should_prefer_host`：`force_host || stream_name == "host-only"`（`#L10`）。声明见 `input/nimbuspipe_workspace/include/nimbuspipe/queue/queue_policy.h#L7-L8`。

### 2.7 队列 / 状态 / ticket

- 工作项结构：`input/nimbuspipe_workspace/include/nimbuspipe/queue/route_queue.h#L14-L18`（`ticket_id` / `route` / `choice`）。
- 队列类：`input/nimbuspipe_workspace/include/nimbuspipe/queue/route_queue.h#L20-L31`，私有成员为 `StreamContext&`、`WindowState`、`TicketStore`、`std::queue<RouteWorkItem>`。
- `submit`：`input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L11-L18`，顺序严格为
  1. `ticket_store_.reserve(route.request_id())`（`#L12`）
  2. `window_state_.observe(route.group(), route.payload_bytes)`（`#L13`）
  3. `backend::choose_route_backend(route, stream_context_, window)`（`#L14`）
  4. `pending_.push(RouteWorkItem{...})`（`#L15`）
  5. `ticket_store_.mark_submitted(ticket_id)`（`#L16`）
  6. `return RouteTicket(ticket_id, window.group.group)`（`#L17`）
- 编号来源：`TicketStore::reserve` 把 `request_id` 与自增计数拼接（`input/nimbuspipe_workspace/src/runtime/queue/ticket_store.cpp#L5-L8`），计数器初值 `2000`（`input/nimbuspipe_workspace/include/nimbuspipe/queue/ticket_store.h#L14`）；`request_id` 形如 `api_name:group:dispatch_id`（`input/nimbuspipe_workspace/src/runtime/route_normalize.cpp#L18`，声明在 `input/nimbuspipe_workspace/include/nimbuspipe/route_request.h#L21`）。
- 状态观测：
  - `WindowState::observe`：`input/nimbuspipe_workspace/src/runtime/state/window_state.cpp#L5-L9`，`small_route_count = payload_bytes <= 65536 ? active_routes + 1 : active_routes`（`#L7`）。
  - `GroupState::snapshot`：`input/nimbuspipe_workspace/src/runtime/state/group_state.cpp#L5-L9`，`ready = group != "offline"`（`#L6`），`active = group == "default" ? 1 : 2`（`#L7`）。
  - `StreamContext::snapshot_for`：`input/nimbuspipe_workspace/src/runtime/stream_context.cpp#L5-L8`，`device_available = stream_name != "host-only"`（`#L6`）。
- **静态推导（可写进说明，但需标注为源码字面推导而非运行观测）**：把上面三处代入可得 `small_route_count` 的最大值为 `2 + 1 = 3`，故 `input/nimbuspipe_workspace/src/backend/backend_selector.cpp#L23` 的 `small_route_count <= 4` 在当前快照字面取值下恒真；`group_ready` 仅在 `group == "offline"` 时为假。据此，`mode` 为 `auto`/`fast`、`group` 非 `offline`、`stream_name` 非 `host-only` 时，判定会落到 `DevicePacketRoute`（`input/nimbuspipe_workspace/src/backend/backend_selector.cpp#L38-L40`）。

### 2.8 后端选择：判定事实与分支

- 事实收集：`input/nimbuspipe_workspace/src/backend/backend_selector.cpp#L16-L26`。五个事实字段（`#L8-L14`）取值如下：
  - `wants_device = stream.device_available && mode != "host"`（`#L21`）
  - `group_ready = window.group.ready`（`#L22`）
  - `small_window = window.small_route_count <= 4`（`#L23`）
  - `host_requested = route.force_host`（`#L24`）
  - `deferred = route.deferred`（`#L25`）
- 分支：`#L35-L41`，优先级为 `DeferredRoute`（`#L35-L37`）> `DevicePacketRoute`（`#L38-L40`）> `HostBufferedRoute`（`#L41`）。
- 枚举与选择结果类型：`input/nimbuspipe_workspace/include/nimbuspipe/backend_choice.h#L7-L16`（`BackendKind` 三值 + `reason` 字符串）。
- **`priority` 不参与选择**：`collect_route_facts` 只读 `stream.device_available`（`#L21`），全仓库 `priority` 仅出现在 `input/nimbuspipe_workspace/src/bindings/binding_converters.cpp#L13`、`input/nimbuspipe_workspace/src/backend/backend_selector.cpp#L33`、`input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L24`、`input/nimbuspipe_workspace/src/runtime/stream_context.cpp#L5-L7`、`input/nimbuspipe_workspace/include/nimbuspipe/stream_context.h#L9` 与 `#L15`、`input/nimbuspipe_workspace/include/nimbuspipe/route_request.h#L11`——即“被传递、被存进快照、但没有任何分支读取”。这一条可以直接写进说明，用于澄清“优先级影响路由选择”的误读。

### 2.9 具体实现候选（三个后端的落地程度）

| 后端 | 声明 | 实现 | 落地程度 |
| --- | --- | --- | --- |
| `DevicePacketRoute` | `input/nimbuspipe_workspace/include/nimbuspipe/backend/cuda_route_backend.h#L9-L10` | `input/nimbuspipe_workspace/src/backend/cuda_route_backend.cpp#L17-L21` → `cuda_backend::launch_route_packets` | 有真实调用链，但 kernel 体是空实现：`input/nimbuspipe_workspace/cuda/route_packet_kernel.cu#L18-L24`（步骤全为 `(void)`），launch 见 `#L26-L29` |
| `HostBufferedRoute` | `input/nimbuspipe_workspace/include/nimbuspipe/backend/host_route_backend.h#L7` | `input/nimbuspipe_workspace/src/backend/host_route_backend.cpp#L5-L8` | 函数体仅 `(void)route;` + 一行注释 |
| `DeferredRoute` | `input/nimbuspipe_workspace/include/nimbuspipe/backend/host_route_backend.h#L8` | `input/nimbuspipe_workspace/src/backend/host_route_backend.cpp#L10-L13` | 同上，`park_deferred_route` 为空实现 |

结论措辞建议：**当前快照能证明“选择逻辑”与“提交入口存在”，不能证明任何后端产生了实际数据传输效果**（`input/nimbuspipe_workspace/cuda/packet_format_kernel.cu#L3-L8` 的 kernel 体同样是 `payload[idx] = payload[idx];` 自赋值）。

### 2.10 返回值的完整推导链

`RouteTicket(ticket_id, window.group.group)`（`input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L17`）→ `text()` 拼 `"route-ticket:" + group + ":" + id`（`input/nimbuspipe_workspace/src/runtime/route_ticket.cpp#L8`）→ pybind 返回（`input/nimbuspipe_workspace/src/bindings/py_route_module.cpp#L15`）。其中 `id` 由 `reserve` 生成（`input/nimbuspipe_workspace/src/runtime/queue/ticket_store.cpp#L7`），而 `request_id` 由 `api_name + ":" + group + ":" + dispatch_id` 组成（`input/nimbuspipe_workspace/src/runtime/route_normalize.cpp#L18`），`dispatch_id` 在 Python 生成绑定层被填成 `41`（`input/nimbuspipe_workspace/python/nimbuspipe/_generated/routing_bindings.py#L12-L13`）。因此对 `route_async(payload, group="train")` 的票面形态在本快照下推导为 `route-ticket:train:route_async:train:41:<counter>`。**这是三处锚点串联得到的字面推导，未经运行验证**（见第 5 节）。

---

## 3. 文档与源码不一致处

采信规则：同一快照内，源码 / 生成绑定 / 绑定表 > docs / notes / examples / tests。依据 `input/nimbuspipe_workspace/README.md#L13-L16`、`input/nimbuspipe_workspace/python/nimbuspipe/_generated/README.md#L7-L8`、`input/nimbuspipe_workspace/docs/design/routing_pipeline.md#L8-L9`、`input/nimbuspipe_workspace/BUILD_NOTES.txt#L10`。

| # | 文档/辅助材料的说法 | 当前源码事实 | 采信与理由 |
| --- | --- | --- | --- |
| 1 | `input/nimbuspipe_workspace/docs/api/routing.md#L3` 给出的签名是 `route_async(payload, *, group=None, mode="auto", priority=None)`，**没有 `stream`** | 实际签名含 `stream=None`：`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_async.py#L17`；`input/nimbuspipe_workspace/examples/route_priority.py#L6-L7` 也在用 `stream=` | 采信源码。文档签名不完整，属遗漏而非冲突 |
| 2 | `input/nimbuspipe_workspace/docs/api/routing.md#L13-L15` 与 `input/nimbuspipe_workspace/docs/release_notes/0.8-routing.md#L3-L5` 把 `auto` 描述为“device-first / 直接设备路径” | `input/nimbuspipe_workspace/src/backend/backend_selector.cpp#L35-L41` 是三路判定，且全仓库不存在 `"auto"` 字面量分支；`DeferredRoute` 与 `HostBufferedRoute` 都是合法结果 | 采信源码。“device-first”至多是**条件性倾向**（需 `group` 就绪、`stream` 可用设备、非 `host`、非 `deferred`）；0.8 笔记自述为历史命名记录（`input/nimbuspipe_workspace/docs/release_notes/0.8-routing.md#L6-L8`） |
| 3 | `input/nimbuspipe_workspace/docs/api/route_options.md#L3` 把 `fast` 与 `auto`/`host`/`defer` 并列为四种 `mode` | Python 侧确实允许 `fast`（`input/nimbuspipe_workspace/python/nimbuspipe/options.py#L8`、`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_validation.py#L6`），但 C++ 侧只在 `input/nimbuspipe_workspace/src/runtime/route_normalize.cpp#L8-L9` 判 `"host"`/`"defer"`，选择器只判 `mode != "host"`（`input/nimbuspipe_workspace/src/backend/backend_selector.cpp#L21`）；全仓库 `"fast"` 仅出现在上述两个 Python 文件 | 采信源码：**当前快照中 `fast` 没有任何专属分支，与 `auto` 等价**。文档的“四种模式”是 API 接受面，不是行为差异面 |
| 4 | `input/nimbuspipe_workspace/python/nimbuspipe/_generated/binding_index.py#L5` 把 `route_status` 标为 `"public"` | 包级导出不含 `route_status`：`input/nimbuspipe_workspace/python/nimbuspipe/__init__.py#L3`、`#L10-L22` 与 `input/nimbuspipe_workspace/python/nimbuspipe/api.py#L9` 均无它；只能从 `_generated.routing_bindings` 取（`input/nimbuspipe_workspace/python/nimbuspipe/_generated/routing_bindings.py#L17-L19`，示例 `input/nimbuspipe_workspace/examples/route_status_poll.py#L1`） | 采信源码。该表的 `"public"` 指“绑定家族的公共名”，不等于“包级公共 API”（见 `input/nimbuspipe_workspace/docs/api/status_and_tickets.md#L7-L8` 的措辞） |
| 5 | `input/nimbuspipe_workspace/python/nimbuspipe/_generated/route_schema.py#L6` 把 `dispatch_id` 列入 `REQUIRED_FIELDS` | 记录创建时 `dispatch_id` 为 `None`（`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_request.py#L23`），`input/nimbuspipe_workspace/python/nimbuspipe/routing/route_async.py#L21` 直接用它提交；`41` 直到绑定层才补上（`input/nimbuspipe_workspace/python/nimbuspipe/_generated/routing_bindings.py#L12-L13`） | 两者可并存但需说明：该“必填”是**绑定层之后**的记录形态，不是 `route_async` 出口处的记录形态。另 `ROUTE_SCHEMA_VERSION`/`REQUIRED_FIELDS` 在快照内无任何引用方（仅定义与 `__all__`，`input/nimbuspipe_workspace/python/nimbuspipe/_generated/route_schema.py#L5-L8`） |
| 6 | `input/nimbuspipe_workspace/docs/design/runtime_bridge.md#L4-L5` 说“binding 解析 dispatch 符号，runtime 负责队列所有权与状态观测” | 与源码一致：`input/nimbuspipe_workspace/src/bindings/generated_route_table.cpp#L13-L21` 只做名字+id 分派，队列与状态在 `input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L11-L18`、`input/nimbuspipe_workspace/src/runtime/state/window_state.cpp#L5-L9` | 一致；该文档可用于术语，但仍需以源码行号锚定 |
| 7 | `input/nimbuspipe_workspace/docs/design/stream_policy.md#L7` 说“stream policy 可以影响路由选择” | 仅通过字面量 `"host-only"` 生效：`input/nimbuspipe_workspace/src/runtime/queue/queue_policy.cpp#L10`（`force_host`）与 `input/nimbuspipe_workspace/src/runtime/stream_context.cpp#L6`（`device_available=false`）；而公共构造器 `stream_for_group` 产出的是 `group:<name>`（`input/nimbuspipe_workspace/python/nimbuspipe/streams.py#L19-L21`） | 采信源码，并把文档强化为**限定表述**：stream 只在取值为 `"host-only"` 时改变判定；`priority` 完全不参与 |
| 8 | `input/nimbuspipe_workspace/notes/api_surface_inventory.txt#L3` 称 `route_async` 是 “package-level route submit helper” | 实际语义更具体：入队并返回 ticket（`input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L11-L18`） | 采信源码。该笔记自述“names only”（`#L9`），为 B 级 |
| 9 | `input/nimbuspipe_workspace/tests/test_backend_choice.cpp#L3-L7` 与 `input/nimbuspipe_workspace/tests/test_route_queue.cpp#L3-L5` 看似覆盖后端/队列 | 前者只比较枚举值，从未调用 `choose_route_backend`；后者 `main` 为空 | 不能作为分支行为证据（详见第 4 节） |
| 10 | `input/nimbuspipe_workspace/python/nimbuspipe/_native.py#L17-L18` 的 `binding_table_version()` 返回 `"checked-in-source-table"` | `input/nimbuspipe_workspace/src/bindings/descriptor_registry.cpp#L6` 的同名符号返回 `"route-descriptors-v3"` | 二者是**不同实现**（Python 是源码发行版占位桩，C++ 是扩展内实现，见 `input/nimbuspipe_workspace/python/nimbuspipe/_native.py#L1-L6`）。引用版本串时必须注明出处，不能混用 |

---

## 4. 候选材料排除

以下材料名字相近或话题相关，但**不能**用来证明 `route_async` 的当前调用链。

| 材料 | 为什么不能证明 | 处理 |
| --- | --- | --- |
| `input/nimbuspipe_workspace/python/nimbuspipe/routing/route_plan.py::RoutePlan` / `::RouteStep` | 仅被导出（`input/nimbuspipe_workspace/python/nimbuspipe/__init__.py#L4`、`input/nimbuspipe_workspace/python/nimbuspipe/routing/__init__.py#L3`），`route_async.py` 未 import；全仓库除导出与自身定义外无引用 | 排除。`input/nimbuspipe_workspace/docs/design/routing_pipeline.md#L5-L6` 提到的“旧图把后端选择放在 route plan 附近”正是应被当前源码否定的旧说法 |
| `input/nimbuspipe_workspace/python/nimbuspipe/routing/route_ticket.py::RouteTicket`（Python 数据类） | `route_async.py` 只 import `routing_bindings` / `options` / `route_request` / `route_validation`（`#L5-L8`）；返回值直接来自 native `str`（`input/nimbuspipe_workspace/python/nimbuspipe/_generated/routing_bindings.py#L14`） | 降级为同名不同物：真正参与的是 C++ `runtime::RouteTicket`（`input/nimbuspipe_workspace/include/nimbuspipe/route_ticket.h#L7-L17`） |
| `input/nimbuspipe_workspace/src/runtime/route_request.cpp::route_request_is_user_visible` | 该函数未在任何 header 声明，也没有调用方（`grep` 仅命中定义处 `#L5-L7`）；它判断的 `"route"`/`"route_async"` 字符串与提交路径无关 | 排除，仅可作“存在旧判定残留”的旁证 |
| `input/nimbuspipe_workspace/src/backend/deferred_route_backend.cpp::deferred_route_can_resume` | 无 header 声明、无调用方（仅 `#L5-L7` 定义）；且其 `"offline"` 判断与 `input/nimbuspipe_workspace/src/runtime/state/group_state.cpp#L6` 重复 | 排除。`DeferredRoute` 的实际触发点是 `input/nimbuspipe_workspace/src/backend/backend_selector.cpp#L35-L36` |
| `input/nimbuspipe_workspace/src/backend/route_backend_matrix.cpp::backend_kind_name` | 仅做枚举→诊断名的映射（`#L5-L12`），无调用方 | 排除，最多用于日志命名 |
| `input/nimbuspipe_workspace/include/nimbuspipe/backend/cuda_route_backend.h#L10` / `input/nimbuspipe_workspace/src/backend/cuda_route_backend.cpp#L23-L27::submit_cuda_small_group_route`、`input/nimbuspipe_workspace/cuda/route_small_group_kernel.cu#L13-L16` | `drain_once` 只调 `submit_cuda_route` / `submit_host_buffered_route` / `park_deferred_route`（`input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L25-L31`），从未调用 small-group 变体 | 排除出主链；标注为“已声明但未接入”的候选实现 |
| `input/nimbuspipe_workspace/include/nimbuspipe/route_api.h#L10::np_route_submit_with_context` | 实现存在（`input/nimbuspipe_workspace/src/runtime/route_runtime.cpp#L16-L19`），但生成路由表只分派 `np_route_submit`（`input/nimbuspipe_workspace/src/bindings/generated_route_table.cpp#L14-L15`），`route_async` 无法到达它 | 排除；如需说明“带显式 context 的备用入口”必须写成未接入 |
| `input/nimbuspipe_workspace/cuda/packet_format_kernel.cu`、`input/nimbuspipe_workspace/cuda/route_reduce_kernel.cu`、`input/nimbuspipe_workspace/cuda/route_window_kernel.cu`、`input/nimbuspipe_workspace/cuda/route_observer_kernel.cu`、`input/nimbuspipe_workspace/cuda/collective_exchange_kernel.cu` | 这些 kernel 未在任何 header 声明，也未被 `cuda_route_backend.cpp` 引用；仅 `launch_route_packets`（`input/nimbuspipe_workspace/cuda/route_packet_kernel.cu#L26-L29`）与 `launch_small_group_route`（`input/nimbuspipe_workspace/cuda/route_small_group_kernel.cu#L13-L16`）有调用侧 | 排除，属“名字相关但不在链上” |
| `input/nimbuspipe_workspace/python/nimbuspipe/routing/batch_route.py::route_batch` | 它是 `route_async` 的**上游调用者**（`#L6`、`#L13`），不构成 `route_async` 自身的实现证据 | 降级；仅可证明 `route_async` 是被复用的公共入口 |
| `input/nimbuspipe_workspace/python/nimbuspipe/collectives/*`（`exchange.py`、`gather.py`、`compatibility.py`）、`input/nimbuspipe_workspace/python/nimbuspipe/_generated/collective_bindings.py`、`input/nimbuspipe_workspace/src/bindings/py_collective_module.cpp`、`input/nimbuspipe_workspace/src/bindings/generated_collective_table.cpp`、`input/nimbuspipe_workspace/src/collectives/*` | 属 collectives 家族：dispatch `61`/`62`（`input/nimbuspipe_workspace/include/nimbuspipe/generated/binding_dispatch_ids.h#L7-L8`），走 `call_collective_binding`（`input/nimbuspipe_workspace/src/bindings/py_collective_module.cpp#L6-L11`，返回的是字面量字符串），与路由表无交集 | 排除。`input/nimbuspipe_workspace/docs/api/collectives.md#L3-L8` 亦自述仅为共同词汇 |
| `input/nimbuspipe_workspace/examples/*.py` 全部 | 只是用法样例；`input/nimbuspipe_workspace/BUILD_NOTES.txt#L10` 与 `input/nimbuspipe_workspace/notes/release_handoff.txt#L7` 明确说明示例短小、不展示完整交接；`input/nimbuspipe_workspace/examples/route_status_poll.py#L1` 还直接依赖私有路径 `_generated` | 背景级。可用于确认“包级导入 `from nimbuspipe import route_async` 是推荐用法”（`input/nimbuspipe_workspace/examples/route_basic.py#L1`） |
| `input/nimbuspipe_workspace/tests/test_route_api.py`、`input/nimbuspipe_workspace/tests/test_generated_bindings.py`、`input/nimbuspipe_workspace/tests/test_backend_choice.cpp`、`input/nimbuspipe_workspace/tests/test_route_queue.cpp`、`input/nimbuspipe_workspace/tests/fixtures/sample_route_options.py` | 断言对象分别是别名字符串（`input/nimbuspipe_workspace/tests/test_route_api.py#L6-L7`）、记录字段（`#L10-L12`）、绑定表行集合（`input/nimbuspipe_workspace/tests/test_generated_bindings.py#L4-L6`）、枚举比较（`input/nimbuspipe_workspace/tests/test_backend_choice.cpp#L5-L6`）、空 `main`（`input/nimbuspipe_workspace/tests/test_route_queue.cpp#L3-L5`）。**没有任何测试执行 `choose_route_backend` 或 `RouteQueue::submit`** | 背景级。可支撑“绑定名/别名约定”，不能支撑分支行为 |
| `input/nimbuspipe_workspace/notes/*.txt` 四份 | `input/nimbuspipe_workspace/notes/api_surface_inventory.txt#L9` 自述 “names only”，`input/nimbuspipe_workspace/notes/route_symbol_inventory.txt#L16` 自述 “not a path map”，`input/nimbuspipe_workspace/notes/binding_descriptor_handoff.txt#L7` 自述不能替代生成文件 | 背景级；`input/nimbuspipe_workspace/notes/route_symbol_inventory.txt#L3-L14` 可作为“需要逐一排除的同名符号清单”使用 |
| `input/nimbuspipe_workspace/tools/compare_doc_symbols.py`、`input/nimbuspipe_workspace/tools/inspect_bindings.py`、`input/nimbuspipe_workspace/tools/list_public_symbols.py` | 分别是正则符号扫描、按 family 分组、打印公共符号名；`input/nimbuspipe_workspace/tools/compare_doc_symbols.py#L6-L18` 的匹配是宽正则 + 子串过滤，必然产生同族噪声（如把 `route_reduce_kernel` 与路由链混在一起） | 排除为证据来源；最多作为清单生成器 |
| `input/nimbuspipe_workspace/python/nimbuspipe/_native.py` | 桩实现，`call_route_binding` 直接 `raise RuntimeError`（`#L9-L10`），docstring 自述“导入该桩不是观察运行时行为的方式”（`#L1-L6`） | 反向证据：证明从源码发行版**无法**观测真实 native 行为 |
| `input/nimbuspipe_workspace/docs/release_notes/0.8-routing.md`、`0.9-routing.md` | 历史叙述（`0.8-routing.md#L6-L8`、`input/nimbuspipe_workspace/docs/release_notes/0.9-routing.md#L7`）；只解释命名与兼容性来源 | 仅作历史脉络，不作实现依据 |

---

## 5. 未确认事项

以下内容**无法**由本次只读文本查看确认为既成事实，写入技术说明时应保留 caveat：

1. **native 扩展的真实行为不可观测。** 快照内 `input/nimbuspipe_workspace/python/nimbuspipe/_native.py` 是抛异常的占位桩（`#L9-L10`），真实 `_native` 需由 `input/nimbuspipe_workspace/src/bindings/py_module.cpp#L9-L13` 编译得到；而快照中**没有** `CMakeLists.txt` / `setup.py` / `setup.cfg`（`input/nimbuspipe_workspace/pyproject.toml#L1-L12` 只有元数据与 `[tool.nimbuspipe]` 开关），因此扩展如何构建、是否与本表链接，未确认。
2. **运行时对象图存在缺口。** `input/nimbuspipe_workspace/include/nimbuspipe/runtime_context.h#L9-L13` 声明了 `RuntimeContext::stream_context()` 与 `route_queue()`，但全仓库**没有任何 `RuntimeContext::` 的定义**（检索仅命中声明处）；`RouteQueue` 的构造函数需要 `StreamContext&`（`input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L9`），却无任何构造点。因此 `np_route_submit` 里 `bridge.route_queue()`（`input/nimbuspipe_workspace/src/runtime/route_runtime.cpp#L12-L13`）如何取得实例，本快照无法闭合。
3. **`drain_once` 无调用方。** 只有声明（`input/nimbuspipe_workspace/include/nimbuspipe/queue/route_queue.h#L24`）与定义（`input/nimbuspipe_workspace/src/runtime/queue/route_queue.cpp#L20`）。因此“入队之后由谁、何时触发后端提交”在当前快照内没有答案；`route_async` 返回 ticket 时后端尚未被调用，这一点可以确认，但“永远不会被调用”不能从静态材料断言。
4. **`convert_route_record` 缺少可见声明。** 定义在 `input/nimbuspipe_workspace/src/bindings/binding_converters.cpp#L8`，调用点在 `input/nimbuspipe_workspace/src/bindings/py_route_module.cpp#L10`，而该文件只 include 了 `binding_route_table.h`（`#L3`），快照内也没有声明它的 header。按 checked-in 文本看，该翻译单元缺少声明；是否能按现状编译通过，未验证（本次禁止编译）。
5. **第 2.7 节的“`small_window` 恒真”是静态推导。** 它依赖 `input/nimbuspipe_workspace/src/runtime/state/group_state.cpp#L7` 与 `input/nimbuspipe_workspace/src/runtime/state/window_state.cpp#L7` 的字面取值；若存在快照外的 `GroupState` 实现或运行时注入，结论会变。未经运行验证。
6. **第 2.10 节的票面字符串是链式推导。** `"route-ticket:<group>:<api_name>:<group>:<dispatch_id>:<counter>"` 由 `input/nimbuspipe_workspace/src/runtime/route_ticket.cpp#L8` + `input/nimbuspipe_workspace/src/runtime/route_normalize.cpp#L18` + `input/nimbuspipe_workspace/src/runtime/queue/ticket_store.cpp#L7` + `input/nimbuspipe_workspace/python/nimbuspipe/_generated/routing_bindings.py#L12-L13` 拼出，未运行确认；计数器起点 `2000`（`input/nimbuspipe_workspace/include/nimbuspipe/queue/ticket_store.h#L14`）也只在该单例生命周期内成立。
7. **常量的语义意图未确认。** `128 * 1024 * 1024`（`input/nimbuspipe_workspace/src/runtime/queue/queue_policy.cpp#L6`）、`65536` 与 `<= 4`（`input/nimbuspipe_workspace/src/runtime/state/window_state.cpp#L7`、`input/nimbuspipe_workspace/src/backend/backend_selector.cpp#L23`）、`2000`（`input/nimbuspipe_workspace/include/nimbuspipe/queue/ticket_store.h#L14`）都只有字面值，快照内无注释或文档说明其设计依据。
8. **`mode="fast"` 的实际差异未确认。** 可以确认“C++ 侧无 `fast` 分支”，但无法确认这是刻意等价还是尚未实现（无 issue/TODO 线索；`grep` 全仓库仅两处 Python 出现）。
9. **collectives 的字面量返回是否代表真实实现未确认。** `input/nimbuspipe_workspace/src/bindings/py_collective_module.cpp#L8-L9` 直接返回 `"exchange-ticket-from-binding"` 等固定字符串，`input/nimbuspipe_workspace/src/collectives/exchange_runtime.cpp`、`input/nimbuspipe_workspace/src/collectives/gather_runtime.cpp` 极短（12 行量级）且未被绑定层引用——这只说明它们不在路由链上，不构成对 collectives 实现的评价。

---

## 6. 未使用外部/运行能力声明

- 本报告**仅使用**本次会话挂载的 `input/nimbuspipe_workspace/` 内公开源码包；未访问任何网络、外部 URL、真实服务、私有仓库或账号后台。
- **未编译、未运行、未导入**该仓库的任何 Python 模块、C++ 代码或 CUDA 代码；未执行任何构建、测试、代码生成器或打包脚本。所有结论均来自对文本的逐文件阅读与 `grep`/`ls` 级别的静态检索。
- 未调用 GPU runtime、OCR、VLM、图像/音频/视频理解、MCP、Skill 或任何 live service。
- 未修改、删除、重命名、覆盖或重新生成 `input/nimbuspipe_workspace/` 下的任何输入文件；本次唯一新增交付物即为本文件 `source_anchor_report.md`。
- 报告未引用任何非公开路径、URL、真实身份/账号、凭证、客户数据或专有素材；所有路径均为仓库相对路径。
- 文中的“推导”“恒真”“等价”等表述均已标注为源码字面推导，并在第 5 节列出对应的未确认边界；未以运行观测的口吻陈述。
