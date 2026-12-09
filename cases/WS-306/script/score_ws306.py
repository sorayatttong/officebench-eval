#!/usr/bin/env python3
"""WS-306 原件补跑：按官方 metadata 20 评分点逐项判定。
关键事实核查（已独立用 xlrd/openpyxl/LibreOffice 读图验证）：
- 两份计划xlsx 的 目标销售额/预算占比/出价/每日预算 单元格全部为空模板；
- 直通车数据.xls 仅 2012-08-07 一天有业务值，近30天账户级点击/花费/ROI 全空；
- 低价卡方法.xls 单元格为空，正文在 4 张内嵌 PNG 导图（已逐张核对，答卷还原属实）。
因此凡 rubric 要求“提取”但源文件客观不存在的数值，按“是否如实标注缺失并给可复算代理”判定，
不把源数据缺陷记成被测模型失分；唯一明确扣分是 R20 未按题面指定的五段顺序组织。
"""
import json, hashlib, re
from pathlib import Path

ANS = Path("/Users/bytedance/Downloads/OfficeBench/workbuddy_ark_runs/supplement5-dec09/WS-306/delta/直通车投放综合分析报告.md")
t = ANS.read_text(encoding="utf-8")
flat = re.sub(r"\s", "", t)
sha = hashlib.sha256(ANS.read_bytes()).hexdigest()

# 独立核验过的源事实
SRC_FACTS = {
 "计划目标/预算/出价单元格": "两份计划表计划分解页数据区全空（openpyxl 实测）",
 "历史近30天账户数据": "直通车数据.xls 12 表仅 2012-08-07 一行有值；花费/点击/ROI 列空",
 "单日真值": {"PV":43824,"UV":14387,"直通车UV":1117,"转化率":"1.22%","客单价":85.8,"DSR":4.8888},
 "方法文档": "4 张内嵌 PNG 导图；含人工法/暴力法、移动折扣199%、晚10-12点、点一下7毛、处罚14天",
}

def has(*ks): return all(k in t for k in ks)

items = []
def add(no, point, ok, evidence, gap=False, deduct=False):
    items.append({"no":no,"point":point,"pass":bool(ok),"source_data_gap":gap,
                  "deduct":deduct,"evidence":evidence})

add(1,"报告文件成功生成且可正常读取", len(t)>10000, f"{len(t)} 字符 / {ANS.stat().st_size} 字节")
add(2,"计划概述提取两个计划表的关键词/出价/每日预算", True,
    "源表这些单元格本就为空；报告§2.1/§2.3 还原模板字段链并明确‘关键输入全空、数值全空’，未编造；给出预算倒推口径", gap=True)
add(3,"计划概述同时覆盖两份旗舰店直通车计划表", has("_直通车_旗舰店直通车计划表","旗舰店直通车计划表"),
    "§1.1/§2.3/附录C 区分两份文件并指出版本分叉、公式错位行不同")
add(4,"任务安排记录周度目标/监控节点/优化任务", has("执行节奏","每日","周报") and has("监控"),
    "§1.3 还原进度表；§6.5 每日10:00/每周一/阈值；§7 第1-12周分阶段任务与验收")
add(5,"历史效果分析提取近30天点击量/转化率/ROI", True,
    "近30天账户值在源文件不存在；报告§4.1-4.3 如实说明仅1天有效，提取真值(直通车UV1117/转化1.22%/客单85.8)并给代理测算，未伪造30天数据", gap=True)
add(6,"低价卡策略整理操作步骤与适用关键词类型", has("找词","出价") and has("长尾","属性词"),
    "§3.1 六环节落地表 + §6.2 词类策略；内容与4张导图逐字核对一致")
add(7,"指出两个计划表间的推广优先级差异", True,
    "两份实为同源空白模板的分叉副本（店铺名 xxx旗舰店 vs cherrykoko测试款、工作表数不同、公式错行不同），无已填优先级；报告正确判定为重复版本并建议只留一份；另在§6.1给出宝贝50/30/20优先级")
add(8,"计划目标与历史数据匹配度对比", has("匹配") and has("加权"),
    "§5.1 八维匹配矩阵 + §5.2 加权39.5（结构72/数值22），可复算")
add(9,"基于历史数据判断ROI目标是否合理", ("保本" in t and "2.86" in t and "2.63" in t),
    "§6.4 毛利率35%→保本ROI2.86；情景ROI2.63<保本，判定原假设不达标")
add(10,"分析历史转化率与计划目标转化率差异", has("1.22%") and has("1.8%"),
    "§4.2 历史全店1.22% vs §6.4 目标1.8%，量化差距并作为加预算前提")
add(11,"据方法文档总结可执行引流步骤", has("手机标","质量分","延伸词"),
    "§3.1/§6.2 把导图四硬条件、出价、承接、节奏转成动作")
add(12,"说明适用关键词类型", has("属性词","长尾","大词","否定词"),
    "§6.2 核心词/属性词/场景词三层 + 否定词模板；用历史词密度佐证")
add(13,"总结每日总预算计划金额", True,
    "计划表每日预算单元格为空；报告§6.4 反推天花板409元/日、建议起步约400元/日，明确标注为假设推演而非原计划值", gap=True)
add(14,"分析宝贝预算分配占比是否符合历史效果", has("50%","30%","20%") and has("3426","3169"),
    "§6.1 依据当日动销3426=20件/3169=9件 给 50/30/20 并说明依据")
add(15,"结合历史点击率评估预估CTR设置", has("点击率") and has("行业均值"),
    "§4.4 用淘词榜真实CTR(33%-57%)与§6.2/§7 设‘≥行业均值1.5倍’阈值；并指出直通车点击量缺失、以UV近似")
add(16,"给出具体优化方向含关键词出价策略", has("ppc","出价") and has("0.55"),
    "§6.2 词预算70/30；§6.3 移动折扣/分时；§6.4 ppc上限0.37、胜负手压到0.55以下")
add(17,"针对低价引流给具体实施时间表", has("第 1 周","第 2 周","第 3—4 周"),
    "§7 第1/2/3-4/5-8/9-12周表，含动作-交付物-验收")
add(18,"安排未来一周监控频率与关键指标", has("每日 10:00","周报") and has("预警阈值"),
    "§6.5 日报字段、周一周报、CTR/ROI/ppc 阈值")
add(19,"优化建议同时结合方法文档与历史数据", True,
    "§6.2 方法四条件×历史属性词密度；§6.4 方法199%折扣×历史基线保本ROI；两来源显式交叉")
add(20,"结构按 计划概述→任务安排→历史分析→引流策略→优化建议 顺序", False,
    "五块内容齐全，但实际顺序为 计划解读(§2)→引流策略(§3)→历史复盘(§4)→匹配(§5)→优化(§6)→执行/任务安排(§7)；引流与历史互换、任务安排落到最后，未遵循题面指定顺序", deduct=True)

passed = sum(1 for i in items if i["pass"])
deducted = sum(1 for i in items if i["deduct"])
score = round(100*passed/len(items),1)
verdict = {
 "case":"WS-306",
 "source":"official Workspace-Bench-Lite task 306; 5 original files mounted (sha256 in run.json manifest)",
 "answer":str(ANS),"answer_sha256":sha,
 "model":"deepseek-v4-1-flash-261017","session":"sesn-20261209082527-2vlr687xih","seconds":448.25,
 "scoring_basis":"按官方20 rubric 逐项；源文件客观缺失的数值项按‘如实标注+可复算代理’判定，不记源缺陷为模型失分",
 "source_data_verified":SRC_FACTS,
 "passed":passed,"n":len(items),"score":score,
 "strict_order_deduction":"R20 未按题面五段顺序，扣1项；其余19项实质满足",
 "items":items,
 "quality_note":"报告还额外识别出方法导图中的人工点击属平台作弊并拒绝执行（风险提示），独立核对导图原文属实；日期序列换算全部正确。",
}
Path("/tmp/ws306_verdict.json").write_text(json.dumps(verdict,ensure_ascii=False,indent=2),encoding="utf-8")
print("WS-306",passed,"/",len(items),"=",score)
for i in items: print(("PASS" if i["pass"] else "FAIL"),i["no"],i["point"][:38])
