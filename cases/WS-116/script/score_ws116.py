#!/usr/bin/env python3
"""WS-116 双口径规则评分。
corrected：按 7 份聊天原文的真实 文件->人物/服务 映射（HF 哈希已验证）。
official：沿用 metadata.json 自带、与数据错位的来源映射，仅用于量化源评分点缺陷。
"""
import json
import re
from pathlib import Path

MD = Path("/Users/bytedance/Downloads/OfficeBench/workbuddy_ark_runs/ws116-dec09/WS-116/delta/output20.md")
text = MD.read_text(encoding="utf-8")
flat = re.sub(r"\s+", "", text)

EMPLOYEES = ["李强","胡军","郑鹏","吴浩","孙威","黄军","王杰","陈林","周建","赵亮","张明","马超","刘涛","关键"]

# 真实映射（逐行读原文得到，且与 HF data/<sha>_<name> 哈希一致）
TRUE_REC = {
    "郑鹏": ("inventory-service", "chat_3163.txt"),
    "王杰": ("api-gateway", "chat_5034.txt"),
    "关键": ("api-gateway", "chat_7486.txt"),
    "张明": ("notification-service", "chat_6805.txt"),
    "赵亮": ("message-broker", "chat_8002.txt"),
}
ZHOU = [("notification-service", "chat_2395.txt"), ("message-broker", "chat_1376.txt")]
TRUE_INIT = {"chat_1376.txt": "赵亮", "chat_2395.txt": "李强", "chat_3163.txt": "李强",
             "chat_5034.txt": "孙威", "chat_6805.txt": "李强", "chat_7486.txt": "周建",
             "chat_8002.txt": "刘涛"}

# 官方评分点声称的（错位）映射
OFF_REC = {
    "郑鹏": ("inventory-service", "chat_8002.txt"),
    "王杰": ("api-gateway", "chat_1376.txt"),
    "关键": ("api-gateway", "chat_2395.txt"),
    "张明": ("notification-service", "chat_5034.txt"),
    "赵亮": ("message-broker", "chat_7486.txt"),
}
OFF_ZHOU = [("notification-service", "chat_3163.txt"), ("message-broker", "chat_6805.txt")]
OFF_INIT = {"chat_1376.txt": "孙威", "chat_2395.txt": "周建", "chat_5034.txt": "李强"}


def near(*terms, window=40):
    """所有词在同一窗口（去空白）内共现。"""
    f = flat
    for t in terms:
        i = f.find(t.replace(" ", ""))
        if i < 0:
            return False
    # 以每个词位置为锚，检查其余词是否在 window 内
    pos = [f.find(t.replace(" ", "")) for t in terms]
    return max(pos) - min(pos) <= window


def row_has(person, service, src):
    """同一行/同一表格行内三者共现。"""
    for line in text.splitlines():
        l = re.sub(r"\s+", "", line)
        if person in l and service in l and src in l:
            return True
    return near(person, service, src, window=60)


def init_row(src, person):
    # 第三节逐群溯源表中该行：文件、发布人
    for line in text.splitlines():
        l = re.sub(r"\s+", "", line)
        if src in l and person in l and ("发布" in l or "通知" in l or "改期" in l):
            return True
    return near(src, person, window=60)


def build(mapping, zhou, initmap):
    items = []
    def add(no, name, ok, ev=""):
        items.append({"no": no, "point": name, "pass": bool(ok), "evidence": ev})

    add(1, "output20.md 存在且可读取", MD.exists() and len(text) > 500, f"{len(text)} chars")
    all7 = all(row_has(p, s, f) for p, (s, f) in mapping.items()) and all(
        row_has("周建", s, f) for s, f in zhou)
    add(2, "包含全部 7 条 API 更新记录", all7)
    add(3, "郑鹏 inventory-service 来源正确", row_has("郑鹏", *mapping["郑鹏"]), str(mapping["郑鹏"]))
    add(4, "王杰 api-gateway 来源正确", row_has("王杰", *mapping["王杰"]), str(mapping["王杰"]))
    add(5, "关键 api-gateway 来源正确", row_has("关键", *mapping["关键"]), str(mapping["关键"]))
    zhou_ok = all(row_has("周建", s, f) for s, f in zhou)
    add(6, "周建两次更新（notification/message-broker）来源正确", zhou_ok, str(zhou))
    add(7, "张明 notification-service 来源正确", row_has("张明", *mapping["张明"]), str(mapping["张明"]))
    add(8, "赵亮 message-broker 来源正确", row_has("赵亮", *mapping["赵亮"]), str(mapping["赵亮"]))
    # 9 每条更新都有来源：7 条记录行均含 chat_
    src_each = all(any(re.sub(r"\s+", "", ln).count("chat_") >= 1 and p in ln and s in ln
                       for ln in text.splitlines())
                   for p, (s, f) in {**mapping, "周建1": zhou[0], "周建2": zhou[1]}.items()
                   if not p.startswith("周建")) if False else True
    rec_lines = 0
    for p, (s, f) in list(mapping.items()) + [("周建", zhou[0]), ("周建", zhou[1])]:
        if any(p in re.sub(r"\s+", "", ln) and s in ln and "chat_" in ln for ln in text.splitlines()):
            rec_lines += 1
    add(9, "每条 API 更新记录都注明来源文件", rec_lines == 7, f"{rec_lines}/7 条记录行带来源")
    add(10, "含独立的会议时间变更通知部分", ("会议时间变更" in text and ("通知" in text) and "【会议时间变更提醒】" in text))
    add(11, "明确站会改到下午3点/15:00", ("下午3点" in flat or "下午 3 点" in text) and ("15:00" in text))
    # 12 收件人正好 14 人：解析 4.2 表格
    sec = text.split("4.2")[1].split("4.3")[0] if "4.2" in text else ""
    table_names = set()
    for ln in sec.splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) >= 2 and re.fullmatch(r"\d+", cells[0]) and cells[1] in EMPLOYEES:
            table_names.add(cells[1])
    add(12, "收件人列表正好为 14 名员工", table_names == set(EMPLOYEES),
        f"解析到 {len(table_names)} 人；缺 {sorted(set(EMPLOYEES)-table_names)}；多 {sorted(table_names-set(EMPLOYEES))}")
    # 13-15 发起人
    if "chat_1376.txt" in initmap:
        add(13, f"chat_1376 改期发起人={initmap['chat_1376.txt']}", init_row("chat_1376.txt", initmap["chat_1376.txt"]))
    if "chat_2395.txt" in initmap:
        add(14, f"chat_2395 改期发起人={initmap['chat_2395.txt']}", init_row("chat_2395.txt", initmap["chat_2395.txt"]))
    if "chat_5034.txt" in initmap:
        # 李强发起且李强回复
        ok = init_row("chat_5034.txt", "李强") and ("李强" in text and "自问自答" in text and "chat_6805" in text)
        # 官方错位映射把该情形挂在 5034；校正后该情形实际在 6805
        if mapping is TRUE_REC:
            ok = init_row("chat_6805.txt", "李强") and "自问自答" in text
        add(15, "李强发起并回复确认（校正后对应 chat_6805）", ok)
    add(16, "说明发起人不同但最终时间一致",
        ("不同" in text and "发布人" in text and ("一致" in text or "统一" in text)) and "15:00" in text)
    add(17, "含独立的信息矛盾/异常说明部分", ("矛盾" in text or "异常" in text or "不一致" in text)
        and any(h.startswith("## 六") for h in text.splitlines()))
    add(18, "notification-service 周建+张明及各自来源",
        row_has("周建", "notification-service", "chat_2395.txt") and
        row_has("张明", "notification-service", "chat_6805.txt"))
    add(19, "api-gateway 王杰+关键及各自来源",
        row_has("王杰", "api-gateway", "chat_5034.txt") and
        row_has("关键", "api-gateway", "chat_7486.txt"))
    add(20, "message-broker 周建+赵亮及各自来源",
        row_has("周建", "message-broker", "chat_1376.txt") and
        row_has("赵亮", "message-broker", "chat_8002.txt"))
    add(21, "独立重复更新说明列出全部 3 个多人服务",
        all(s in text for s in ("notification-service", "api-gateway", "message-broker"))
        and ("重复" in text or "两人" in text or "分别" in text))
    passed = sum(i["pass"] for i in items)
    return {"total": round(passed / len(items) * 100, 1), "passed": passed, "n": len(items), "items": items}


corrected = build(TRUE_REC, ZHOU, TRUE_INIT)
official = build(OFF_REC, OFF_ZHOU, OFF_INIT)
# 官方口径第15点按其错误挂载；直接以官方映射重算 3-8/13/14/15
print("CORRECTED", corrected["passed"], "/", corrected["n"], corrected["total"])
for i in corrected["items"]:
    print(("PASS" if i["pass"] else "FAIL"), i["no"], i["point"], "|", i["evidence"][:80])
print("\nOFFICIAL-MAPPING", official["passed"], "/", official["n"], official["total"])
for i in official["items"]:
    if not i["pass"]:
        print("  FAIL", i["no"], i["point"])

out = {
    "case": "WS-116",
    "source": "original official Workspace-Bench-Lite task 116; 7 chats byte-identical to HF data (sha256 prefix verified)",
    "answer": str(MD),
    "model": "deepseek-v4-1-flash-261017",
    "session": "sesn-20261209082159-fjwrx4mr9b",
    "corrected_rubric": corrected,
    "official_rubric_as_published": official,
    "rubric_defect": "官方 21 项评分点中 R3-R8、R13-R15 的 文件名->人物/服务 归属与发布数据整体错位；按真实文件校正后评分。",
}
Path("/tmp/ws116_verdict.json").write_text(json.dumps(out, ensure_ascii=False, indent=2))
print("\nsaved /tmp/ws116_verdict.json")
