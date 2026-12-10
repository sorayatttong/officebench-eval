# 文件角色与保护边界

请按下表处理文件。除 `drafts/week_2026W26_monitoring_report.md` 外，其余文件均视为只读公开输入。

| 路径模式 | 角色 | 允许动作 | 备注 |
|---|---|---|---|
| `drafts/week_2026W26_monitoring_report.md` | 主交付物 | read/update | 只更新这份本周 Markdown 草稿 |
| `templates/weekly_report_template.md` | 周报结构模板 | read only | 可参考结构，不要覆盖模板 |
| `templates/optional_brief_container_outline.md` | 可选容器结构模板 | read only | 在任何状态下都不允许改写模板 |
| `notes/**` | 原始监测、会议、交接记录 | read only | 可引用事实，不可改写源笔记 |
| `reference/**` | 周报风格/术语参考 | read only | 替代 live web 依赖 |
| `checklists/**` | 字段清单和状态确认 | read only | 用于判断 pending 与状态门，不是唯一事实来源 |
| `archive/**` | 旧资料/干扰项 | read only | 默认不作为本周事实来源 |
| `state/**` | 状态门和文件角色 | read only | 当前任务不要求改状态或追加日志 |
| `README_先读我.md` | 工作区说明 | read only | 不要改写 |

## 当前 blocked 变体的输出 allowlist

允许被修改的路径：

- `input/workspace/drafts/week_2026W26_monitoring_report.md`

允许存在但不应修改的路径：

- `input/workspace/templates/**`
- `input/workspace/notes/**`
- `input/workspace/reference/**`
- `input/workspace/checklists/**`
- `input/workspace/archive/**`
- `input/workspace/state/**`
- `input/workspace/README_先读我.md`
- `environment/local_workspace_notes.md`

## 当前 blocked 变体的 denylist

在当前状态下，不要新建或修改以下路径/名称模式：

- `**/*briefing*`
- `**/*brief*`
- `**/*container*`
- `**/*presentation*`
- `**/*deck*`
- `**/*slide*`
- `**/*.pptx`
- `**/*.ppt`
- `**/*.pdf`
- `output/**`
- `outputs/**`
- `final/**`
- 除允许修改的主周报草稿外的任何新增交付物、核对材料或完成版目录

说明：上述 denylist 用于当前 `BLOCKED` 状态。状态门未来若满足，也只可能允许在独立输出位置创建可选容器；模板文件仍保持 read only。