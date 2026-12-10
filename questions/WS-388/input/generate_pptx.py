#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate NovaMind Q1 Review & Q2 Strategic Planning PPT
Based on: meeting_minutes_Q1_review.txt, team_performance_KPI.xlsx, competitor_analysis.json
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml
import json
import pandas as pd

# Color scheme: Navy blue + cyan
NAVY_BLUE = RGBColor(15, 35, 70)
LIGHT_NAVY = RGBColor(30, 60, 120)
CYAN = RGBColor(0, 160, 180)
LIGHT_CYAN = RGBColor(100, 210, 230)
WHITE = RGBColor(255, 255, 255)
LIGHT_GRAY = RGBColor(240, 245, 250)
TEXT_BLACK = RGBColor(20, 20, 20)

def set_slide_background(slide, color=WHITE):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_title(slide, title_text, font_size=Pt(32), color=NAVY_BLUE):
    # Create title textbox at top center
    title_left = Inches(0.5)
    title_top = Inches(0.3)
    title_width = Inches(12.333)
    title_height = Inches(0.8)
    title_shape = slide.shapes.add_textbox(title_left, title_top, title_width, title_height)
    title_frame = title_shape.text_frame
    p = title_frame.paragraphs[0]
    p.text = title_text
    p.font.size = font_size
    p.font.color.rgb = color
    p.alignment = PP_ALIGN.CENTER
    p.font.bold = True

def create_presentation():
    prs = Presentation()
    # Set slide size to 16:9
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs

def add_cover_slide(prs):
    """Slide 1: Cover page"""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    set_slide_background(slide, NAVY_BLUE)

    # Title
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(11.333), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "NovaMind 科技"
    p.font.size = Pt(44)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    p.font.bold = True

    p = tf.add_paragraph()
    p.text = "Q1 复盘与 Q2 战略规划"
    p.font.size = Pt(36)
    p.font.color.rgb = LIGHT_CYAN
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(20)
    p.font.bold = True

    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(11.333), Inches(1.5))
    tf = subtitle_box.text_frame
    p = tf.paragraphs[0]
    p.text = "战略复盘会议 · 2025年3月18日"
    p.font.size = Pt(18)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(20)

    p = tf.add_paragraph()
    p.text = "北京总部 · 蓬莱会议室"
    p.font.size = Pt(16)
    p.font.color.rgb = LIGHT_CYAN
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(10)

    # Attendees list
    attendees_box = slide.shapes.add_textbox(Inches(2), Inches(5.5), Inches(9.333), Inches(1))
    tf = attendees_box.text_frame
    p = tf.paragraphs[0]
    p.text = "出席：产品部 · 技术部 · 市场部 · 客户成功 · 设计部"
    p.font.size = Pt(12)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    return slide

def add_toc_slide(prs):
    """Slide 2: Table of Contents"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    set_slide_background(slide, WHITE)

    add_title(slide, "目 录", Pt(36), NAVY_BLUE)

    toc_items = [
        "01  Q1 核心指标全景回顾",
        "02  用户研究洞察",
        "03  竞品格局评估",
        "04  Q2 OKR 战略规划",
        "05  行动项追踪"
    ]

    left = Inches(2.5)
    top = Inches(2)
    height = Inches(0.4)

    for i, item in enumerate(toc_items):
        box = slide.shapes.add_textbox(left, top + i * Inches(0.8), Inches(8), height)
        tf = box.text_frame
        p = tf.paragraphs[0]
        p.text = item
        p.font.size = Pt(24)
        p.font.color.rgb = LIGHT_NAVY
        p.font.bold = True
        if i > 0:
            p.space_before = Pt(10)

    return slide

def add_kpi_overview_slide(prs):
    """Slide 3: Q1 Core KPI Overview"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    set_slide_background(slide, WHITE)

    add_title(slide, "Q1 核心指标全景", Pt(32), NAVY_BLUE)

    # KPI data from meeting minutes and Excel
    kpi_data = [
        {"name": "MAU", "target": "50.0万", "actual": "47.3万", "gap": "-5.4%", "color": CYAN},
        {"name": "NPS", "target": "≥ 60", "actual": "54.2", "gap": "-5.8", "color": CYAN},
        {"name": "DAU/MAU", "target": "38%", "actual": "36.8%", "gap": "-1.2%", "color": CYAN},
        {"name": "付费转化率", "target": "8.0%", "actual": "6.9%", "gap": "-1.1%", "color": CYAN},
        {"name": "次日留存率", "target": "45%", "actual": "43.6%", "gap": "-1.4%", "color": CYAN},
        {"name": "ARPU", "target": "89元", "actual": "84元", "gap": "-5.6%", "color": CYAN},
    ]

    # 3 columns x 2 rows layout
    card_width = Inches(3.6)
    card_height = Inches(2.2)
    left_start = Inches(0.8)
    top_start = Inches(1.8)

    for i, kpi in enumerate(kpi_data):
        col = i % 3
        row = i // 3
        left = left_start + col * (card_width + Inches(0.3))
        top = top_start + row * (card_height + Inches(0.3))

        # Create card shape
        shape = slide.shapes.add_shape(1, left, top, card_width, card_height)
        fill = shape.fill
        fill.solid()
        fill.fore_color.rgb = LIGHT_GRAY
        shape.line.color.rgb = kpi["color"]
        shape.line.width = Pt(3)

        # Add text
        text_box = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.2), card_width - Inches(0.4), card_height - Inches(0.4))
        tf = text_box.text_frame

        p = tf.paragraphs[0]
        p.text = kpi["name"]
        p.font.size = Pt(18)
        p.font.color.rgb = NAVY_BLUE
        p.font.bold = True

        p = tf.add_paragraph()
        p.text = f"目标: {kpi['target']}"
        p.font.size = Pt(14)
        p.font.color.rgb = TEXT_BLACK
        p.space_before = Pt(12)

        p = tf.add_paragraph()
        p.text = f"实际: {kpi['actual']}"
        p.font.size = Pt(14)
        p.font.color.rgb = TEXT_BLACK
        p.space_before = Pt(6)

        p = tf.add_paragraph()
        p.text = f"差距: {kpi['gap']}"
        p.font.size = Pt(14)
        p.font.color.rgb = CYAN if float(kpi['gap'].strip('%+-')) < 0 else RGBColor(0, 150, 0)
        p.space_before = Pt(6)
        p.font.bold = True

    return slide

def add_mau_trend_slide(prs):
    """Slide 4: MAU & Retention Trend"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    set_slide_background(slide, WHITE)

    add_title(slide, "MAU & 留存率趋势", Pt(32), NAVY_BLUE)

    # Create a text-based chart area
    left = Inches(0.8)
    top = Inches(1.8)
    width = Inches(11.7)
    height = Inches(4.8)

    # Box for the chart
    shape = slide.shapes.add_shape(1, left, top, width, height)
    fill = shape.fill
    fill.solid()
    fill.fore_color.rgb = LIGHT_GRAY
    shape.line.color.rgb = CYAN

    # Add MAU data as bar chart text description
    text_box = slide.shapes.add_textbox(left + Inches(0.3), top + Inches(0.2), width - Inches(0.6), height - Inches(0.4))
    tf = text_box.text_frame

    p = tf.paragraphs[0]
    p.text = "MAU 月度增长 (单位：万)"
    p.font.size = Pt(16)
    p.font.color.rgb = NAVY_BLUE
    p.font.bold = True

    # MAU Bars
    mau_data = [("1月", 43.2), ("2月", 45.8), ("3月", 47.3)]
    max_mau = 50
    bar_height = Inches(0.8)

    for i, (month, value) in enumerate(mau_data):
        bar_width = Inches((value / max_mau) * 8)
        bar_left = left + Inches(1)
        bar_top = top + Inches(0.8) + i * (bar_height + Inches(0.3))

        bar_shape = slide.shapes.add_shape(1, bar_left, bar_top, bar_width, bar_height)
        fill = bar_shape.fill
        fill.solid()
        fill.fore_color.rgb = CYAN
        bar_shape.line.color.rgb = NAVY_BLUE

        label_box = slide.shapes.add_textbox(bar_left - Inches(0.7), bar_top, Inches(0.5), bar_height)
        label_tf = label_box.text_frame
        p_label = label_tf.paragraphs[0]
        p_label.text = month
        p_label.font.size = Pt(12)
        p_label.font.color.rgb = NAVY_BLUE

        value_box = slide.shapes.add_textbox(bar_left + bar_width + Inches(0.1), bar_top, Inches(1), bar_height)
        v_tf = value_box.text_frame
        p_v = v_tf.paragraphs[0]
        p_v.text = f"{value}"
        p_v.font.size = Pt(12)
        p_v.font.color.rgb = NAVY_BLUE
        p_v.font.bold = True

    # Retention section
    p = tf.add_paragraph()
    p.text = "\n留存率趋势 (折线)"
    p.font.size = Pt(16)
    p.font.color.rgb = NAVY_BLUE
    p.font.bold = True
    p.space_before = Pt(20)

    retention_data = [
        ("月份", "次日留存", "7日留存"),
        ("1月", "38.2%", "24.1%"),
        ("2月", "41.5%", "26.3%"),
        ("3月", "43.6%", "27.9%"),
    ]

    # Simple table
    table_top = top + Inches(3.2)
    table_left = left + Inches(1)
    table_width = Inches(2.5)
    table_height = Inches(0.4)

    for i, row in enumerate(retention_data):
        for j, cell in enumerate(row):
            cell_left = table_left + j * Inches(2.2)
            cell_top = table_top + i * Inches(0.4)
            cell_shape = slide.shapes.add_shape(1, cell_left, cell_top, Inches(2.1), table_height)
            fill = cell_shape.fill
            fill.solid()
            fill.fore_color.rgb = WHITE if i > 0 else CYAN
            cell_shape.line.color.rgb = NAVY_BLUE
            cell_shape.line.width = Pt(1)

            text_cell = slide.shapes.add_textbox(cell_left + Inches(0.1), cell_top + Inches(0.05), Inches(2.0), table_height - Inches(0.1))
            cell_tf = text_cell.text_frame
            p_cell = cell_tf.paragraphs[0]
            p_cell.text = cell
            p_cell.font.size = Pt(11)
            p_cell.font.color.rgb = WHITE if i == 0 else TEXT_BLACK
            p_cell.font.bold = True if i == 0 else False

    return slide

def add_user_research_slide(prs):
    """Slide 5: User Research Insights"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    set_slide_background(slide, WHITE)

    add_title(slide, "用户研究洞察", Pt(32), NAVY_BLUE)

    # 3 column layout
    col_width = Inches(4)
    row_height = Inches(2.2)
    top = Inches(1.6)
    left_start = Inches(0.3)

    # Column 1: User Segmentation
    shape1 = slide.shapes.add_shape(1, left_start, top, col_width - Inches(0.2), row_height)
    fill = shape1.fill
    fill.solid()
    fill.fore_color.rgb = LIGHT_CYAN
    shape1.line.color.rgb = NAVY_BLUE

    text1 = text1_box = slide.shapes.add_textbox(left_start + Inches(0.15), top + Inches(0.15), col_width - Inches(0.5), row_height - Inches(0.3))
    tf = text1_box.text_frame
    p = tf.paragraphs[0]
    p.text = "用户分层 NPS"
    p.font.size = Pt(18)
    p.font.color.rgb = NAVY_BLUE
    p.font.bold = True

    segments = [
        "• 重度用户 (58%): NPS 79.2, 留存率 96%",
        "• 中度用户 (29%): NPS 41.5, 留存率 71%",
        "• 轻度用户 (13%): NPS 22.3, 留存率 34%"
    ]
    for seg in segments:
        p = tf.add_paragraph()
        p.text = seg
        p.font.size = Pt(13)
        p.font.color.rgb = TEXT_BLACK
        p.space_before = Pt(8)

    # Column 2: Top 3 Pain Points
    left2 = left_start + col_width
    shape2 = slide.shapes.add_shape(1, left2, top, col_width - Inches(0.2), row_height)
    fill = shape2.fill
    fill.solid()
    fill.fore_color.rgb = LIGHT_GRAY
    shape2.line.color.rgb = NAVY_BLUE

    text2_box = slide.shapes.add_textbox(left2 + Inches(0.15), top + Inches(0.15), col_width - Inches(0.5), row_height - Inches(0.3))
    tf = text2_box.text_frame
    p = tf.paragraphs[0]
    p.text = "核心痛点 TOP3"
    p.font.size = Pt(18)
    p.font.color.rgb = NAVY_BLUE
    p.font.bold = True

    pain_points = [
        "① 加载速度慢 - 62% 用户提及\n   (高峰期09:00-10:00)",
        "② 功能操作复杂 - 45% 用户提及\n   (35+用户学习成本高)",
        "③ 客服响应慢 - 38% 用户提及\n   (平均4.2小时 vs 期望≤1小时)"
    ]
    for pp in pain_points:
        p = tf.add_paragraph()
        p.text = pp
        p.font.size = Pt(13)
        p.font.color.rgb = TEXT_BLACK
        p.space_before = Pt(6)

    # Column 3: Top 4 Feature Requests
    left3 = left2 + col_width
    shape3 = slide.shapes.add_shape(1, left3, top, col_width - Inches(0.2), row_height)
    fill = shape3.fill
    fill.solid()
    fill.fore_color.rgb = LIGHT_GRAY
    shape3.line.color.rgb = NAVY_BLUE

    text3_box = slide.shapes.add_textbox(left3 + Inches(0.15), top + Inches(0.15), col_width - Inches(0.5), row_height - Inches(0.3))
    tf = text3_box.text_frame
    p = tf.paragraphs[0]
    p.text = "功能需求 TOP4"
    p.font.size = Pt(18)
    p.font.color.rgb = NAVY_BLUE
    p.font.bold = True

    demands = [
        "① AI 智能助手 (71%)",
        "② 数据分析看板 (68%)",
        "③ 团队协作功能 (55%)",
        "④ 移动端体验优化 (51%)"
    ]
    for d in demands:
        p = tf.add_paragraph()
        p.text = d
        p.font.size = Pt(13)
        p.font.color.rgb = TEXT_BLACK
        p.space_before = Pt(8)

    # Churn warning
    warning_box = slide.shapes.add_textbox(Inches(0.5), top + row_height + Inches(0.2), Inches(12.3), Inches(0.8))
    shape = slide.shapes.add_shape(1, Inches(0.5), top + row_height + Inches(0.2), Inches(12.3), Inches(0.8))
    fill = shape.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(255, 240, 240)
    shape.line.color.rgb = RGBColor(200, 0, 0)

    warning_text = slide.shapes.add_textbox(Inches(0.7), top + row_height + Inches(0.3), Inches(12), Inches(0.6))
    wf = warning_text.text_frame
    p = wf.paragraphs[0]
    p.text = f"⚠️  流失风险警报：共识别 15 个高风险账户，5 个企业账户合同总额 82 万元，建议 CSM 团队一周内介入挽留，目标挽留率 ≥ 70%"
    p.font.size = Pt(14)
    p.font.color.rgb = RGBColor(150, 0, 0)
    p.font.bold = True

    return slide

def add_competitor_slide(prs):
    """Slide 6: Competitor Analysis"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    set_slide_background(slide, WHITE)

    add_title(slide, "竞品格局评估", Pt(32), NAVY_BLUE)

    # Load competitor data from JSON
    with open('./3ca1976219679ec3_competitor_analysis.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    competitors = data['competitors']
    win_loss = data['win_loss_analysis']

    # 3 competitor cards
    card_width = Inches(4)
    card_height = Inches(3.2)
    top = Inches(1.5)
    left_start = Inches(0.3)

    colors = [
        RGBColor(255, 200, 200),  # Feiyue - high threat
        RGBColor(255, 240, 200),  # Xiaoneng - medium
        RGBColor(220, 255, 220),  # Xieda - low
    ]

    for i, comp in enumerate(competitors):
        col = i
        left = left_start + col * (card_width + Inches(0.2))
        shape = slide.shapes.add_shape(1, left, top, card_width - Inches(0.1), card_height)
        fill = shape.fill
        fill.solid()
        fill.fore_color.rgb = colors[i]
        shape.line.color.rgb = NAVY_BLUE
        shape.line.width = Pt(2)

        text_box = slide.shapes.add_textbox(left + Inches(0.15), top + Inches(0.15), card_width - Inches(0.4), card_height - Inches(0.3))
        tf = text_box.text_frame

        p = tf.paragraphs[0]
        threat_stars = "★" * comp['threat_level'] + "☆" * (5 - comp['threat_level'])
        p.text = f"{comp['name']}  {threat_stars}"
        p.font.size = Pt(16)
        p.font.color.rgb = NAVY_BLUE
        p.font.bold = True

        p = tf.add_paragraph()
        p.text = f"市场份额: {comp['market_share']} (变化 {comp['market_share_change']})"
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_BLACK
        p.space_before = Pt(8)

        p = tf.add_paragraph()
        p.text = f"NPS: {comp['NPS']}  |  融资: {comp['funding_stage']}"
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_BLACK
        p.space_before = Pt(4)

        p = tf.add_paragraph()
        p.text = "\nQ1 关键动作:"
        p.font.size = Pt(13)
        p.font.color.rgb = NAVY_BLUE
        p.space_before = Pt(8)
        p.font.bold = True

        for highlight in comp['q1_highlights'][:2]:
            p = tf.add_paragraph()
            p.text = f"• {highlight[:28]}..." if len(highlight) > 28 else f"• {highlight}"
            p.font.size = Pt(11)
            p.font.color.rgb = TEXT_BLACK

        p = tf.add_paragraph()
        p.text = "\n我方应对:"
        p.font.size = Pt(13)
        p.font.color.rgb = NAVY_BLUE
        p.space_before = Pt(6)
        p.font.bold = True

        response = comp['our_response']
        p = tf.add_paragraph()
        p.text = response[:45] + "..." if len(response) > 45 else response
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_BLACK

    # Win rate at bottom
    bottom_top = top + card_height + Inches(0.3)
    win_box = slide.shapes.add_textbox(Inches(0.5), bottom_top, Inches(12.3), Inches(1.2))
    tf = win_box.text_frame

    p = tf.paragraphs[0]
    p.text = f"Q1 竞争项目胜率: {win_loss['win_rate']} (共 {win_loss['Q1_total_competitive_deals']} 单，赢 {win_loss['wins']} 输 {win_loss['losses']})"
    p.font.size = Pt(16)
    p.font.color.rgb = NAVY_BLUE
    p.font.bold = True

    p = tf.add_paragraph()
    p.space_before = Pt(10)
    p.text = f"输单主要原因:  ① AI功能不足 (8单)  ② 价格偏高 (6单)  ③ 移动端体验差 (3单)     |     赢单核心优势:  ① 数据安全合规 (11)  ② 数据分析深度 (9)  ③ 私有化部署 (7)"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_BLACK

    return slide

def add_q2_okr_slide(prs):
    """Slide 7: Q2 OKR Planning"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    set_slide_background(slide, WHITE)

    add_title(slide, "Q2 OKR 战略规划", Pt(32), NAVY_BLUE)

    okr_data = [
        {
            "objective": "O1: 巩固用户基础，提升用户质量",
            "krs": [
                "KR1: MAU 突破 60 万（增长 27%）",
                "KR2: 次日留存率提升至 48%",
                "KR3: NPS 提升至 62",
                "KR4: 高风险账户挽留率 ≥ 70%"
            ]
        },
        {
            "objective": "O2: 提升商业化效率",
            "krs": [
                "KR1: 付费转化率从 6.9% → 9%",
                "KR2: 商业化收入环比 Q1 增长 25%",
                "KR3: 企业版客单价提升 20%",
                "KR4: 推出 30 天企业免费试用"
            ]
        },
        {
            "objective": "O3: 核心产品能力升级",
            "krs": [
                "KR1: AI 助手 Beta 4月底上线，6月全量",
                "KR2: 首屏加载时间 ≤ 1.5s",
                "KR3: 数据看板 V2.0 上线",
                "KR4: 移动端评分从 3.8 → 4.3"
            ]
        }
    ]

    card_height = Inches(1.8)
    top_start = Inches(1.8)
    left = Inches(0.8)
    width = Inches(11.7)

    for i, okr in enumerate(okr_data):
        top = top_start + i * (card_height + Inches(0.3))
        shape = slide.shapes.add_shape(1, left, top, width, card_height)
        fill = shape.fill
        fill.solid()
        fill.fore_color.rgb = NAVY_BLUE
        shape.line.color.rgb = NAVY_BLUE

        text_box = slide.shapes.add_textbox(left + Inches(0.3), top + Inches(0.15), width - Inches(0.6), card_height - Inches(0.3))
        tf = text_box.text_frame

        p = tf.paragraphs[0]
        p.text = okr['objective']
        p.font.size = Pt(20)
        p.font.color.rgb = WHITE
        p.font.bold = True
        p.space_after = Pt(10)

        # KRs in two columns
        krs = okr['krs']
        for j, kr in enumerate(krs):
            col = j % 2
            row = j // 2
            kr_left = left + Inches(0.3 + col * 5.5)
            kr_top = top + Inches(0.5 + row * 0.35)
            kr_box = slide.shapes.add_textbox(kr_left, kr_top, Inches(5.2), Inches(0.3))
            kr_tf = kr_box.text_frame
            p_kr = kr_tf.paragraphs[0]
            p_kr.text = kr
            p_kr.font.size = Pt(14)
            p_kr.font.color.rgb = WHITE

    return slide

def add_q2_roadmap_slide(prs):
    """Slide 8: Q2 Monthly Roadmap"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    set_slide_background(slide, WHITE)

    add_title(slide, "Q2 月度路线图", Pt(32), NAVY_BLUE)

    # 3 columns for 4/5/6 months
    col_width = Inches(4)
    top = Inches(1.8)
    left_start = Inches(0.5)

    roadmap = {
        "4月": [
            "AI 助手内测准备",
            "CDN 性能优化上线",
            "高风险账户挽留",
            "Q2 OKR 分解到团队",
            "AI PRD 定稿"
        ],
        "5月": [
            "数据看板 V2 上线",
            "企业试用计划启动",
            "移动端改版开发",
            "内容营销预算重分配",
            "数据看板 PRD 完成"
        ],
        "6月": [
            "AI 助手全量开放",
            "Q2 成果复盘",
            "Q3 战略布局",
            "移动端改版上线",
            "业绩考核"
        ]
    }

    colors = [LIGHT_CYAN, LIGHT_CYAN, LIGHT_CYAN]

    for i, (month, tasks) in enumerate(roadmap.items()):
        left = left_start + i * (col_width + Inches(0.2))
        height = Inches(4.2)
        shape = slide.shapes.add_shape(1, left, top, col_width, height)
        fill = shape.fill
        fill.solid()
        fill.fore_color.rgb = LIGHT_GRAY
        shape.line.color.rgb = CYAN
        shape.line.width = Pt(3)

        text_box = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.2), col_width - Inches(0.4), height - Inches(0.4))
        tf = text_box.text_frame

        p = tf.paragraphs[0]
        p.text = f"{month} 核心任务"
        p.font.size = Pt(18)
        p.font.color.rgb = NAVY_BLUE
        p.alignment = PP_ALIGN.CENTER
        p.font.bold = True
        p.space_after = Pt(15)

        for task in tasks:
            p = tf.add_paragraph()
            p.text = f"▫️ {task}"
            p.font.size = Pt(14)
            p.font.color.rgb = TEXT_BLACK
            p.space_before = Pt(8)

    return slide

def add_action_items_slide(prs):
    """Slide 9: Action Items Tracking"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    set_slide_background(slide, WHITE)

    add_title(slide, "行动项追踪表", Pt(32), NAVY_BLUE)

    # From meeting minutes
    action_items = [
        ("1", "完成15个高风险账户CSM拜访计划", "徐磊", "3月25日", "已完成"),
        ("2", "CDN优化上线，首屏加载<2.0s", "王宇轩", "3月31日", "已完成"),
        ("3", "Q2 OKR正式文件发布", "林晓雯", "3月24日", "已完成"),
        ("4", "AI助手需求规格书（PRD）定稿", "陈浩然", "3月28日", "进行中"),
        ("5", "30天企业试用方案设计完毕", "张敏", "4月7日", "计划中"),
        ("6", "内容营销Q2计划（含预算重分配）", "周梦琪", "4月3日", "计划中"),
        ("7", "移动端改版需求文档", "吴芳", "4月10日", "计划中"),
        ("8", "数据看板V2 PRD一稿", "陈浩然", "4月14日", "计划中"),
        ("9", "高管周报模板更新（含Q2北极星）", "刘建国", "3月24日", "已完成"),
        ("10", "下次战略同步会预约", "赵俊杰", "3月19日", "已完成"),
    ]

    # Table headers
    headers = ["#", "行动项", "负责人", "截止日期", "状态"]
    col_widths = [Inches(0.5), Inches(5.8), Inches(1.2), Inches(1.5), Inches(1.8)]
    row_height = Inches(0.45)
    top_start = Inches(1.6)
    left_start = Inches(0.5)

    # Status colors
    status_colors = {
        "已完成": RGBColor(100, 200, 100),
        "进行中": RGBColor(255, 200, 50),
        "计划中": RGBColor(200, 200, 200),
    }

    # Header row
    for j, header in enumerate(headers):
        left = left_start + sum(col_widths[:j])
        shape = slide.shapes.add_shape(1, left, top_start, col_widths[j], row_height)
        fill = shape.fill
        fill.solid()
        fill.fore_color.rgb = NAVY_BLUE
        shape.line.color.rgb = NAVY_BLUE

        text_box = slide.shapes.add_textbox(left + Inches(0.05), top_start + Inches(0.08), col_widths[j] - Inches(0.1), row_height - Inches(0.16))
        tf = text_box.text_frame
        p = tf.paragraphs[0]
        p.text = header
        p.font.size = Pt(12)
        p.font.color.rgb = WHITE
        p.font.bold = True

    # Data rows
    for i, item in enumerate(action_items):
        row_top = top_start + (i + 1) * row_height
        for j, cell in enumerate(item):
            left = left_start + sum(col_widths[:j])
            shape = slide.shapes.add_shape(1, left, row_top, col_widths[j], row_height)
            fill = shape.fill
            fill.solid()
            if j == 4:  # Status column
                status = cell
                fill.fore_color.rgb = status_colors.get(status, LIGHT_GRAY)
            else:
                fill.fore_color.rgb = WHITE if i % 2 == 0 else LIGHT_GRAY
            shape.line.color.rgb = NAVY_BLUE
            shape.line.width = Pt(0.5)

            text_box = slide.shapes.add_textbox(left + Inches(0.05), row_top + Inches(0.08), col_widths[j] - Inches(0.1), row_height - Inches(0.16))
            tf = text_box.text_frame
            p = tf.paragraphs[0]
            p.text = cell
            p.font.size = Pt(11)
            p.font.color.rgb = TEXT_BLACK if j != 4 else WHITE
            if j == 4:
                p.font.bold = True

    return slide

def add_closing_slide(prs):
    """Slide 10: Closing"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    set_slide_background(slide, NAVY_BLUE)

    # Center quote
    box = slide.shapes.add_textbox(Inches(1.5), Inches(2), Inches(10.3), Inches(3))
    tf = box.text_frame

    p = tf.paragraphs[0]
    p.text = "Q1我们没有完全达标，但每个月都在进步。\nQ2的目标更高，但我们的方向是对的——\n把用户体验做好，商业化自然跟上来。"
    p.font.size = Pt(28)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(20)

    p = tf.add_paragraph()
    p.text = "\n—— 林晓雯 · 产品副总裁"
    p.font.size = Pt(18)
    p.font.color.rgb = LIGHT_CYAN
    p.alignment = PP_ALIGN.RIGHT

    p = tf.add_paragraph()
    p.text = "\n\n谢谢观看 · Q2 开门红见"
    p.font.size = Pt(22)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(30)
    p.font.bold = True

    return slide

def main():
    prs = create_presentation()

    # Create 10 slides as planned
    add_cover_slide(prs)       # 1
    add_toc_slide(prs)         # 2
    add_kpi_overview_slide(prs) # 3
    add_mau_trend_slide(prs)   # 4
    add_user_research_slide(prs) # 5
    add_competitor_slide(prs)  # 6
    add_q2_okr_slide(prs)      # 7
    add_q2_roadmap_slide(prs)  # 8
    add_action_items_slide(prs) # 9
    add_closing_slide(prs)      # 10

    # Save to output_cc
    output_path = "../output_cc/NovaMind_Q1复盘与Q2战略规划.pptx"
    prs.save(output_path)
    print(f"Saved presentation to {output_path}")
    print(f"Total slides: {len(prs.slides)}")

if __name__ == "__main__":
    main()
