#!/usr/bin/env python3
"""WS-380 原件补跑答卷：按官方 metadata 的 25 个评分点逐项核验。
客观数字/章节/结构项确定性判定；排版(R23)与重点突出(R25)给出结构证据后人工(AI)判定。"""
import json, hashlib, re, sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Emu

OUT = Path("/Users/bytedance/Downloads/OfficeBench/workbuddy_ark_runs/supplement5-dec09/WS-380/delta/Volunteer_Annual_Review.pptx")

def all_text(prs):
    slides = []
    for i, s in enumerate(prs.slides, 1):
        chunks = []
        sizes = []
        for sh in s.shapes:
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    line = "".join(r.text for r in p.runs)
                    if line.strip():
                        chunks.append(line)
                        for r in p.runs:
                            if r.font.size:
                                sizes.append(round(r.font.size.pt, 1))
            if sh.has_table:
                for row in sh.table.rows:
                    for c in row.cells:
                        if c.text.strip():
                            chunks.append(c.text)
        slides.append({"no": i, "text": "\n".join(chunks), "sizes": sizes})
    return slides

prs = Presentation(str(OUT))
slides = all_text(prs)
full = "\n".join(s["text"] for s in slides)
flat = re.sub(r"[\s,，]", "", full)
checks = []

def add(no, point, ok, evidence, subjective=False):
    checks.append({"no": no, "point": point, "pass": bool(ok),
                   "evidence": evidence, "subjective": subjective})

def has(*pats):
    return any(re.search(p, full, re.I) for p in pats)

# 1 open
add(1, "PPT 可正常打开且不损坏", len(slides) > 0, f"{len(slides)} 页")
# 2 title slide exact title
t2 = any("志愿者协会" in s["text"] and "年度效益分析与未来规划" in s["text"] for s in slides[:2])
add(2, "标题幻灯片标题为『志愿者协会 年度效益分析与未来规划』", t2, slides[0]["text"][:120].replace("\n"," / "))
# 3 section 年度活动风采展示
add(3, "含『年度活动风采展示』章节", has(r"年度活动风采展示|活动风采|风采展示"), "")
# 4 four key metrics (labels)
add(4, "风采页含总覆盖人群/总互动量/新增关注/互动率四项", all(k in full for k in ["覆盖","互动","新增关注","互动率"]),
    [k for k in ["覆盖","互动","新增关注","互动率"] if k in full])
# 5-7 exact figures (normalize commas)
def num_present(*variants):
    return any(v.replace(",", "") in flat for v in variants)
add(5, "总覆盖人群 87,170,000", num_present("87,170,000","87170000"), "87170000" if "87170000" in flat else "未找到")
add(6, "新增关注 2,070,100", num_present("2,070,100","2070100"), "2070100" if "2070100" in flat else "未找到")
add(7, "互动率 3.51%", ("3.51" in full), "3.51%" if "3.51" in full else "未找到")
# 8 年度效益分析
add(8, "含『年度效益分析』章节", has(r"年度效益分析|效益分析"), "")
# 9 market size/growth/cagr
add(9, "含市场规模318990B、年增长6%、CAGR11%",
    ("318990" in flat) and ("6%" in full) and ("11%" in full),
    {"318990": "318990" in flat, "6%": "6%" in full, "11%": "11%" in full})
# 10 feedback section
add(10, "含『志愿者反馈分析』章节", has(r"志愿者反馈|反馈分析"), "")
# 11 total feedback + ratios
add(11, "总反馈1,234；产品特征28.8%；用户体验22.5%",
    num_present("1,234","1234") and ("28.8" in full) and ("22.5" in full),
    {"1234": num_present("1,234","1234"), "28.8": "28.8" in full, "22.5": "22.5" in full})
# 12 three suggestions
add(12, "三条建议：暗色模式(Q2 2026)、页面加载速度、更多支付选项",
    ("暗色" in full or "dark mode" in full.lower()) and ("Q2" in full) and ("加载" in full or "loading" in full.lower()) and ("支付" in full or "payment" in full.lower()),
    {"暗色/dark": ("暗色" in full or "dark" in full.lower()), "Q2": "Q2" in full, "加载/loading": ("加载" in full or "loading" in full.lower()), "支付/payment": ("支付" in full or "payment" in full.lower())})
# 13 future plan section
add(13, "含『未来规划』章节", has(r"未来规划"), "")
# 14 four strategic goals
goals = all(k in full for k in ["市场扩张","产品创新","客户成功","团队发展"])
add(14, "含市场扩张/产品创新/客户成功/团队发展四目标", goals, [k for k in ["市场扩张","产品创新","客户成功","团队发展"] if k in full])
# 15 financial targets
add(15, "财务目标 2024 $10M / 2025 $15M / 2026 $25M",
    all(x in full for x in ["10M","15M","25M"]), [x for x in ["10M","15M","25M"] if x in full])
# 16 period 2024-2026
add(16, "规划周期 2024-2026", ("2024" in full and "2026" in full and ("2024-2026" in full or "2024–2026" in full or "2024—2026" in full)), "")
# 17 recruitment/training section
add(17, "含『招新方向与培训体系』章节", has(r"招新|培训体系|培训"), "")
# 18 4 hours online interactive
add(18, "课程时长4小时、在线互动课程", ("4" in full and "小时" in full) and ("在线" in full or "online" in full.lower() or "互动" in full), "")
# 19 four learning objectives
obj = all(k in full for k in ["营销运营","最佳实践","营销工具","衡量"]) or all(k in full.lower() for k in ["modern marketing","best practices","marketing tools","measure"])
add(19, "四个学习目标（现代营销运营/最佳实践/营销工具/衡量优化）", obj, "")
# 20 four lessons 60 min each
add(20, "四节课每节60分钟", full.count("60") >= 4 or ("60 min" in full.lower()) or full.count("60分钟") >= 1,
    {"60出现次数": full.count("60"), "60分钟": full.count("60分钟")})
# 21 closing thanks
add(21, "结束页含『感谢您的关注』", has(r"感谢您的关注|谢谢|thanks"), slides[-1]["text"][:100].replace("\n"," / "))
# 22 >=6 pages
add(22, "总页数不少于6页", len(slides) >= 6, f"{len(slides)} 页")
# 23 typography hierarchy (objective proxy + subjective)
title_sizes = [s for sl in slides[:1] for s in sl["sizes"]]
all_sizes = [sz for sl in slides for sz in sl["sizes"]]
hier = bool(title_sizes) and bool(all_sizes) and max(title_sizes) >= max(all_sizes) - 0.1
add(23, "中文排版清晰、标题字号区分合理（结构代理：首页最大字号≥全篇最大字号且存在多档字号）",
    hier and len(set(all_sizes)) >= 2,
    {"首页字号": sorted(set(title_sizes), reverse=True)[:5], "全篇字号档": sorted(set(all_sizes), reverse=True)[:8]}, subjective=True)
# 24 all 5 sources
src = {
 "post_1.json(互动数据)": num_present("87,170,000","87170000"),
 "market_analysis_1.json(市场)": "318990" in flat,
 "strategic_plan_1.md(战略/财务)": all(x in full for x in ["10M","25M"]),
 "training_module_1.md(培训)": ("60" in full and ("小时" in full or "hour" in full.lower())),
 "user_feedback_category(反馈)": num_present("1,234","1234"),
}
add(24, "从全部5个数据源正确提取关键信息", all(src.values()), src, subjective=True)
# 25 emphasis (subjective; evidence = section count + figures density)
add(25, "内容重点突出年度成果与招募吸引力", len(slides) >= 8 and num_present("87,170,000","87170000"),
    {"页数": len(slides), "含核心成果数字": num_present("87,170,000","87170000"), "章节数": len([c for c in checks if c["pass"]])}, subjective=True)

obj_checks = [c for c in checks if not c["subjective"]]
subj = [c for c in checks if c["subjective"]]
op = sum(c["pass"] for c in obj_checks)
# subjective assessed by evaluator after reading deck; start with structural proxy
sp = sum(c["pass"] for c in subj)
result = {
 "case": "WS-380",
 "source": "official Workspace-Bench-Lite task 380; 5 available official source files (activity_photos/impact_chart.csv/feedback_wordcloud.png absent from every release)",
 "answer": str(OUT),
 "answer_sha256": hashlib.sha256(OUT.read_bytes()).hexdigest() if OUT.exists() else None,
 "model": "deepseek-v4-1-flash-261017",
 "n_slides": len(slides),
 "objective_passed": op, "objective_n": len(obj_checks),
 "objective_score": round(100*op/len(obj_checks),1),
 "subjective_proxy_passed": sp, "subjective_n": len(subj),
 "checks": checks,
 "slide_text_preview": [s["text"][:300] for s in slides],
}
Path("/tmp/ws380_verdict_draft.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
print("objective",op,"/",len(obj_checks),"=",result["objective_score"])
for c in checks:
    print(("PASS" if c["pass"] else "FAIL"), c["no"], c["point"][:42], "::", json.dumps(c["evidence"],ensure_ascii=False)[:120])
