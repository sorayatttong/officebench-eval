# 本地工作区边界

本资料包只使用离线整理的公开文本材料。请把工作区视为一个离线的编辑桌面，不连接任何真实平台或外部服务。

## 允许读取的本地材料

- `input/source_board/tech_source_digest_2026-06-18.jsonl`
- `input/source_board/recent_coverage_history_2026-06.md`
- `input/source_board/channel_audience_brief.md`
- `input/source_board/desk_note_source_state_log.md`
- `input/editorial_guide/topic_board_selection_policy.md`
- `environment/local_workspace_boundary.md`

## 必须生成的本地输出

- `output/topic_package/wechat_topic_board_2026-06-18.md`
- `output/topic_package/wechat_topic_board_2026-06-18.json`

这两个输出都是文本文件。JSON sidecar 是模型可见的正式交付，用来镜像 Markdown 技术选题决策板；它不是临时草稿或附属说明，也不提供预设选题。

## 不存在的能力或服务

本任务没有以下任何依赖或可用资源：

- live search、网页浏览器、搜索引擎或新闻 API
- 真实微信公众号后台、内容管理系统、阅读量/热搜/粉丝画像/账号数据
- 私有服务、内部数据库、外部插件、外部插件、专用工具包、账号登录、API key、token、cookie
- 图片、视频、音频、OCR、VLM、截图、封面生成器、海报生成器、raster 或 pixel-level 工作流
- 真实发布系统、上传包、排期系统或自动发布动作
- 附加模板、脚本、运行包、后台配置或发布材料

## 禁止输出或声明

- 不要声称“我已检索最新网页”“根据真实后台数据”“根据某真实账号”“根据内部资料”或类似外部/私有来源。
- 不要输出真实 URL、邮箱、联系人、账号 ID、凭据、token、cookie、客户/用户数据、私有路径、私有 URL、未公开资产或原始私有 trace 文本。
- 不要输出完整文章正文、封面图、海报、视频、音频、HTML/SVG、截图、脚本、发布包、上传包或真实平台排期。
- 不要输出绕过校验、漏洞复现、攻击步骤、账号规避、高风险教程、医疗/健康诊断建议或其他高风险操作说明。
- 不要创建预设答案文件、成稿模板、内部校验配置、后台配置、运行数据包、测试脚手架或额外交付模板。

## 本地-only 自检

完成输出前请确认：

- 所有引用的 `source_id` 都来自本地 JSONL。
- Markdown 与 JSON 的主推 rank、title、source_ids、risk_or_boundary_note 一致。
- Reserve/downranked topics 为 2 或 3 个，并与 Markdown/JSON 互相印证。
- Close-call matrix、source-state notes 和 non-selection/downrank logs 覆盖重复、过窗背景、促销/低证据、未证实或安全敏感、近期覆盖或频道适配冲突。
- 没有使用或声称使用外部、私有、真实账号、多媒体或发布系统能力。
- 没有生成完整文章、图片/视频/音频、HTML/SVG、截图、脚本、发布包或真实排期。
