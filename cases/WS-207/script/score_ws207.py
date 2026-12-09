#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""WS-207 对照官方 20 rubric 评分。
被评对象：held7-dec08/WS-207-SYN 的模拟补件卷《人才评价.xlsx》。
背景：官方题面要求的《5-通用人才画像（模型）.xlsx》在全量包/归档恢复区/本地均缺失；
SYN 卷挂载的是评测方自造的同名模拟模型表（权重15/25/25/15/20、80分档），
与官方 rubric 给定答案键（权重20/25/25/15/15、85优秀线、期望88/82/85/92）不同尺。
本脚本把交付物逐点对照官方 rubric 与 4 份真实简历，区分：
  - 结构/简历事实点（不依赖缺失模型表）
  - 官方计分键点（依赖缺失的官方模型表）
"""
import json, re, hashlib
import openpyxl

ANS = "/Users/bytedance/Downloads/OfficeBench/workbuddy_ark_runs/held7-dec08/WS-207-SYN/delta/人才评价.xlsx"
OUT = "/tmp/ws207_verdict.json"

wb = openpyxl.load_workbook(ANS, data_only=False)
sheets = wb.sheetnames
texts = []
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None:
                texts.append(str(c.value))
T = "\n".join(texts)
N = re.sub(r"\s+", "", T)

def has(*pats):
    return all(re.sub(r"\s+", "", p) in N for p in pats)

def has_any(*pats):
    return any(re.sub(r"\s+", "", p) in N for p in pats)

# 复算两套权重下的分数（档位取自答卷“评分汇总/分项证据”）
tiers = {"赵思远": [3, 3, 2, 2, 2], "张浩然": [3, 3, 3, 3, 2],
         "王佳宁": [3, 3, 3, 3, 2], "李雨辰": [3, 3, 3, 3, 3]}
W_SYN = [15, 25, 25, 15, 20]
W_OFF = [20, 25, 25, 15, 15]
def score(t, w): return round(sum(a * b / 3 for a, b in zip(t, w)), 2)
syn_scores = {k: score(v, W_SYN) for k, v in tiers.items()}
offw_scores = {k: score(v, W_OFF) for k, v in tiers.items()}
official_key = {"赵思远": 88, "张浩然": 82, "王佳宁": 85, "李雨辰": 92}

checks = []
def add(no, point, passed, evidence, kind="fact_or_struct", note=""):
    checks.append({"no": no, "point": point, "pass": bool(passed),
                   "evidence": evidence, "kind": kind, "note": note})

# R1 工作表名称
need_sheets = ["人才评价结果", "评价标准说明"]
add(1, "含两个工作表，名称分别为‘人才评价结果’‘评价标准说明’",
    all(s in sheets for s in need_sheets),
    {"实际工作表": sheets}, kind="structure",
    note="实际为 评分汇总/分项证据/综合评价/评分口径/评分试算，无官方指定表名。")

# R2 结果表 8 列（实质字段是否齐全）
cols8 = ["姓名", "教育背景", "专业技能", "实践经验", "综合素质", "岗位匹配度", "综合评分", "综合评价"]
present = {
    "姓名": has_any("候选人", "姓名"),
    "教育背景": "教育背景" in N, "专业技能": "专业技能" in N,
    "实践经验": "实践经验" in N, "综合素质": "综合素质" in N,
    "岗位匹配度": "岗位匹配度" in N, "综合评分": "综合评分" in N,
    "综合评价": "综合评价" in N,
}
add(2, "结果表含姓名/教育背景/专业技能/实践经验/综合素质/岗位匹配度/综合评分/综合评价 8 列",
    all(present.values()), present, kind="structure",
    note="‘姓名’写作‘候选人’，五维度同时拆成档位列+得分列；8 类字段实质齐全，按实质判通过，表头字面不同。")

# R3 四候选人 4 行
four = ["赵思远", "张浩然", "王佳宁", "李雨辰"]
add(3, "结果表含四位候选人共 4 行", all(x in N for x in four),
    {"出现名单": [x for x in four if x in N]}, kind="structure")

# R4-R7 分数 + 事实
add(4, "赵思远 88 分且毕业院校为北京中医药大学东方学院",
    syn_scores["赵思远"] == 88 and has_any("东方学院", "Oriental"),
    {"答卷分": syn_scores["赵思远"], "官方键": 88,
     "院校证据": has_any("Oriental", "东方学院")}, kind="score_key",
    note="院校事实正确（英文 School of Oriental Medicine, Beijing University of Chinese Medicine）；分数80≠88。")
add(5, "张浩然 82 分且获医院查房技能比赛优秀奖",
    syn_scores["张浩然"] == 82 and has("查房技能比赛", "优秀奖") or
    (syn_scores["张浩然"] == 82 and has_any("ward round skills competition", "Excellence Award")),
    {"答卷分": syn_scores["张浩然"], "官方键": 82,
     "查房优秀奖": has_any("ward round skills competition", "Excellence Award", "优秀奖")},
    kind="score_key", note="获奖事实正确；分数93.33≠82。")
add(6, "王佳宁 85 分、女、持普通话二级乙等",
    False,
    {"答卷分": syn_scores["王佳宁"], "官方键": 85,
     "性别女": has_any("Female", "性别:女", "Gender: Female"),
     "普通话二级乙等": has_any("二级乙等", "二级乙", "Level 2 Grade B", "Grade B")},
    kind="score_key",
    note="分数93.33≠85；答卷未记录性别；普通话仅写‘二级/Putonghua Level 2’，无乙等。注：发布的英文简历本身把等级译作 Level 2，甲乙等信息在源文件中已丢失。")
add(7, "李雨辰 92 分、获评优秀实习生、同时加入两个社团",
    syn_scores["李雨辰"] == 92 and has_any("优秀实习生", "Excellent Intern") and
    has_any("社长", "Director") and has_any("Acupuncture and Massage Club", "针灸推拿社"),
    {"答卷分": syn_scores["李雨辰"], "官方键": 92,
     "优秀实习生": has_any("优秀实习生", "Excellent Intern"),
     "两社团": has_any("社长", "Director") and has_any("Acupuncture and Massage Club", "针灸推拿")},
    kind="score_key", note="优秀实习生+两社团事实正确；分数100≠92。")

# R8 李教育时间
add(8, "李雨辰教育时间 2013.09-2018.07", has("2013.09-2018.07"),
    {"命中": has("2013.09-2018.07")}, kind="fact")

# R9 赵实习单位
add(9, "赵思远实习单位含唐山市第二医院、保定市中医医院",
    has_any("Tangshan Second Hospital", "唐山第二") and has_any("Baoding Traditional Chinese Medicine", "保定中医"),
    {"唐山二院": has_any("Tangshan Second Hospital", "唐山第二"),
     "保定中医院": has_any("Baoding Traditional Chinese Medicine", "保定中医")}, kind="fact")

# R10 五维度
dims = ["教育背景", "专业技能", "实践经验", "综合素质", "岗位匹配度"]
add(10, "评价标准说明列出 5 个评价维度", all(d in N for d in dims),
    {d: (d in N) for d in dims}, kind="structure",
    note="五维度齐全，位于‘评分口径’表（非官方表名‘评价标准说明’）。")

# R11 权重
add(11, "权重 教育20/专业25/实践25/综合15/匹配15", W_SYN == W_OFF,
    {"答卷权重": dict(zip(dims, W_SYN)), "官方权重": dict(zip(dims, W_OFF))},
    kind="score_key", note="答卷/模拟模型表用 教育15/匹配20，与官方 教育20/匹配15 相反。")

# R12 85 优秀线 + 四人均优秀
add(12, "定义85分以上为优秀且四人均≥85为优秀",
    has("85") and has_any("优秀") and all(v >= 85 for v in syn_scores.values()),
    {"答卷阈值": "80（优先面试）", "答卷分": syn_scores,
     "官方阈值": 85, "赵思远是否≥85": syn_scores["赵思远"] >= 85},
    kind="score_key", note="答卷用80分‘优先面试’，无‘优秀/85’定义；且赵思远80<85。")

# R13 四人均中医学（中医骨伤方向）
major_each = all(x in N for x in ["中医骨伤方向"]) and \
    N.count("Traditional Chinese Medicine(Traditional Chinese Medicine Orthopedics)".replace(" ", "")) >= 4
add(13, "四人均为中医学（中医骨伤方向）",
    has("中医骨伤方向") and has_any("Traditional Chinese Medicine Orthopedics"),
    {"中文‘中医骨伤方向’出现": N.count("中医骨伤方向"),
     "英文专业串出现": N.count("TraditionalChineseMedicine(TraditionalChineseMedicineOrthopedics)")},
    kind="fact")

# R14 四人均持保健按摩师中级 —— 逐人核查“分项证据”表是否在该人证据中确认
ws_ev = wb["分项证据"]
person_cert = {}
for r in ws_ev.iter_rows(min_row=5, max_row=24):
    name = r[0].value
    blob = " ".join(str(c.value) for c in r if c.value is not None)
    if name in four:
        person_cert.setdefault(name, False)
        if ("保健按摩师" in blob) or ("masseur" in blob.lower()):
            person_cert[name] = True
add(14, "四人均持有保健按摩师中级职业资格证书",
    all(person_cert.values()),
    {"逐人在分项证据中确认证书": person_cert,
     "简历事实": "四份简历均含 Intermediate professional qualification certificate for health masseur（事实成立）"},
    kind="fact", note="覆盖不全而非事实错误：简历四人都有，但答卷仅赵思远在证据行明确引用，张/王/李未逐人确认（王仅在面试建议里写‘待核验’）。")

# R15 五年制本科毕业
add(15, "四人均完成五年制本科全课程学习并毕业",
    N.count("五年制") >= 4 and has_any("2011.09-2016.07", "2012.09-2017.07", "2014.09-2019.07", "2013.09-2018.07"),
    {"‘五年制’次数": N.count("五年制"),
     "四组学制日期": [d for d in ["2011.09-2016.07", "2012.09-2017.07", "2014.09-2019.07", "2013.09-2018.07"] if d in N]},
    kind="fact")

# R16 李 普通话二甲 + C1
add(16, "李雨辰持普通话二级甲等 + 机动车C1驾驶证",
    has_any("二级甲等", "二级甲", "Level 2 Grade A") and has_any("C1", "Driving License"),
    {"普通话等级": "仅‘普通话二级/Putonghua Level 2’，无甲等",
     "C1驾照": has_any("C1"), "DrivingLicense": has_any("Driving License")},
    kind="fact",
    note="C1 在李雨辰简历中存在但答卷完全未提取；甲等在英文译本中被 flattens 为 Level 2。")

# R17 赵 DR/CT/MRI
add(17, "赵思远熟悉 DR/CT/MRI 基础阅片、辅助影像诊断",
    has_any("DR, CT, and MRI", "DR、CT、MRI") and has_any("assist in imaging diagnosis", "辅助影像诊断"),
    {"命中": has_any("DR, CT, and MRI")}, kind="fact")

# R18 王 三伏贴
add(18, "王佳宁参与冬病夏治三伏贴，负责配穴/贴敷/健康宣教",
    has_any("Sanfu Patching", "三伏贴") and has_any("acupoint allocation", "配穴") and
    has_any("patching", "贴敷") and has_any("health education", "健康宣教"),
    {"三伏贴": has_any("Sanfu Patching", "三伏贴"),
     "配穴": has_any("acupoint allocation"), "贴敷": has_any("patching"),
     "宣教": has_any("health education")}, kind="fact")

# R19 张 四科室轮转 + 四项操作
add(19, "张浩然轮转骨伤/针灸/内科/急诊，熟练换药/拆线/清创/包扎",
    has_any("orthopedics, acupuncture, internal medicine, and emergency") and
    has_any("dressing changes, suture removal, debridement, and bandaging"),
    {"四科室": has_any("orthopedics, acupuncture, internal medicine, and emergency"),
     "四操作": has_any("dressing changes, suture removal, debridement, and bandaging")}, kind="fact")

# R20 可打开
add(20, "文件格式正确、可正常打开读取", True,
    {"engine": "openpyxl", "sheets": sheets, "sha256": hashlib.sha256(open(ANS, "rb").read()).hexdigest()},
    kind="structure")

passed = sum(1 for c in checks if c["pass"])
fact_struct = [c for c in checks if c["kind"] in ("fact", "structure")]
fs_pass = sum(1 for c in fact_struct if c["pass"])
score_key = [c for c in checks if c["kind"] == "score_key"]
sk_pass = sum(1 for c in score_key if c["pass"])

verdict = {
    "case": "WS-207",
    "lane": "模拟补件·官方rubric对照（非官方原件口径）",
    "answer": ANS,
    "answer_sha256": hashlib.sha256(open(ANS, "rb").read()).hexdigest(),
    "session": "sesn-20261208031542-6h680aslzm",
    "official_model_table_status": "全源缺失（全量包/归档恢复区/本地均无 5-通用人才画像（模型）.xlsx，仅有4份无关通用模板）",
    "synthetic_model_table": "SYN 挂载自造表，明示‘权重与分档为试跑新设’：教育15/专业25/实践25/综合15/匹配20，80分优先面试",
    "official_key": {"weights": W_OFF, "threshold_excellent": 85, "scores": official_key},
    "syn_recomputed_scores": syn_scores,
    "reweighted_with_official_weights_but_same_tiers": offw_scores,
    "reweight_note": "即便把答卷档位套上官方权重，得 81.67/95/95/100，仍不等于官方 88/82/85/92；说明差异不仅是权重，缺失官方模型表的逐人分档逻辑不可复现。",
    "total_passed": passed, "total_n": 20, "score": round(passed / 20 * 100, 1),
    "fact_struct_passed": f"{fs_pass}/{len(fact_struct)}",
    "score_key_passed": f"{sk_pass}/{len(score_key)}（官方计分键6项全不符，根因是官方模型表缺失+模拟表不同尺）",
    "checks": checks,
}
json.dump(verdict, open(OUT, "w"), ensure_ascii=False, indent=1)
print(f"WS-207 {passed}/20 = {verdict['score']}  事实结构 {fs_pass}/{len(fact_struct)}  计分键 {sk_pass}/{len(score_key)}")
for c in checks:
    print(("PASS" if c["pass"] else "FAIL"), c["no"], c["point"][:46])
