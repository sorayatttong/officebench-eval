#!/usr/bin/env python3
"""用官方 wordc_007 test_outputs.py 的同一套断言/helper 判定原件补跑答卷。"""
import json
import sys
import hashlib
from pathlib import Path

TESTS = Path("/tmp/sup5/.officebench-scoring/docops-source/tasks/composite_same_type__wordc_007_delete_blank_page_and_generate_profile_seed/tests")
sys.path.insert(0, str(TESTS))
import verifier_utils as vu  # noqa

OUT = Path("/Users/bytedance/Downloads/OfficeBench/workbuddy_ark_runs/supplement5-dec09/wordc_007/delta/submission/wordc_007_delete_blank_page_and_generate_profile_seed.docx")
SEED = Path("/tmp/sup5/.officebench-scoring/docops-source/tasks/composite_same_type__wordc_007_delete_blank_page_and_generate_profile_seed/environment/wordc_007_delete_blank_page_and_generate_profile_seed.docx")

checks = []

def record(name, fn):
    try:
        fn()
        checks.append({"check": name, "pass": True, "error": None})
    except Exception as e:
        checks.append({"check": name, "pass": False, "error": f"{type(e).__name__}: {e}"})

doc = vu.Document(str(OUT))

def c1():
    assert doc.paragraphs, "Output document must contain visible resume content."
record("output paragraphs non-empty", c1)

def c2():
    assert doc.paragraphs[0].text.strip() == "Jordan Hale", repr(doc.paragraphs[0].text.strip())
record("first paragraph text == 'Jordan Hale'", c2)

def c3():
    assert not vu.docx_has_page_break(doc.paragraphs[0]), "page break retained"
record("first paragraph has no page break", c3)

texts = vu.docx_texts(doc)

def c4():
    assert texts[0] == "Jordan Hale", repr(texts[0])
record("first visible text == 'Jordan Hale'", c4)

def c5():
    assert len(texts) == 3, f"found {len(texts)}: {texts}"
record("exactly 3 text segments (name + 2 profile lines)", c5)

def c6():
    vu.assert_prefixed_items(texts[1:3], ["Commissioning:", "Vendor coordination:"], "Candidate profile")
record("two profile lines prefixes Commissioning:/Vendor coordination:", c6)

def c7():
    profile = vu.normalize_text(" ".join(texts[1:3]))
    assert "commissioning" in profile and "vendor" in profile, profile
record("profile mentions commissioning and vendor", c7)

passed = sum(c["pass"] for c in checks)
result = {
    "case": "wordc_007",
    "source": "official DocOps composite task (delete blank page -> generate 2 profile lines); official seed sha256 prefix 3512b04d3cf18d06",
    "answer": str(OUT),
    "answer_sha256": hashlib.sha256(OUT.read_bytes()).hexdigest(),
    "seed_sha256": hashlib.sha256(SEED.read_bytes()).hexdigest(),
    "model": "deepseek-v4-1-flash-261017",
    "session": "sesn-20261209082526-hpawyumvqr",
    "verifier": "official tests/test_outputs.py::verify_task (same verifier_utils helpers, path-adapted)",
    "passed": passed,
    "n": len(checks),
    "score": round(100.0 * passed / len(checks), 1),
    "texts_observed": texts,
    "checks": checks,
}
Path("/tmp/wordc007_verdict.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))
