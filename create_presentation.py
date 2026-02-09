from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
import os

# Create presentation
prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(7.5)

def add_title_slide(title, subtitle):
    """Add a title slide"""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)

    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = title
    title_p = title_frame.paragraphs[0]
    title_p.alignment = PP_ALIGN.CENTER
    title_p.font.size = Pt(40)
    title_p.font.bold = True
    title_p.font.color.rgb = RGBColor(16, 163, 127)  # OpenAI green

    # Add subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.7), Inches(9), Inches(0.8))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = subtitle
    subtitle_p = subtitle_frame.paragraphs[0]
    subtitle_p.alignment = PP_ALIGN.CENTER
    subtitle_p.font.size = Pt(20)
    subtitle_p.font.color.rgb = RGBColor(100, 100, 100)

    # Add date
    date_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.8), Inches(9), Inches(0.4))
    date_frame = date_box.text_frame
    date_frame.text = "February 2026"
    date_p = date_frame.paragraphs[0]
    date_p.alignment = PP_ALIGN.CENTER
    date_p.font.size = Pt(14)
    date_p.font.color.rgb = RGBColor(120, 120, 120)

    return slide

def add_content_slide(title, content_lines):
    """Add a content slide with title and bullet points"""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)

    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = title
    title_p = title_frame.paragraphs[0]
    title_p.font.size = Pt(28)
    title_p.font.bold = True
    title_p.font.color.rgb = RGBColor(50, 50, 50)

    # Add content
    content_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.2), Inches(8.6), Inches(5.8))
    text_frame = content_box.text_frame
    text_frame.word_wrap = True

    for i, line in enumerate(content_lines):
        if i > 0:
            text_frame.add_paragraph()
        p = text_frame.paragraphs[i]
        p.text = line
        p.font.size = Pt(16)
        p.level = 0
        p.space_after = Pt(12)
        if line.startswith("  "):  # Sub-bullet
            p.level = 1
            p.text = line.strip()
            p.font.size = Pt(14)

    return slide

def add_image_slide(title, image_path, description=""):
    """Add a slide with an image"""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)

    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = title
    title_p = title_frame.paragraphs[0]
    title_p.font.size = Pt(28)
    title_p.font.bold = True
    title_p.font.color.rgb = RGBColor(50, 50, 50)

    # Add image
    if os.path.exists(image_path):
        left = Inches(1)
        top = Inches(1.2)
        width = Inches(8)
        slide.shapes.add_picture(image_path, left, top, width=width)

    # Add description if provided
    if description:
        desc_box = slide.shapes.add_textbox(Inches(0.7), Inches(6.5), Inches(8.6), Inches(0.8))
        desc_frame = desc_box.text_frame
        desc_frame.text = description
        desc_p = desc_frame.paragraphs[0]
        desc_p.font.size = Pt(12)
        desc_p.font.italic = True
        desc_p.font.color.rgb = RGBColor(100, 100, 100)

    return slide

# SLIDE 1: Title Slide
add_title_slide(
    "The AI Race 2025-2026",
    "OpenAI vs Anthropic vs Google Gemini vs DeepSeek - Competitive Analysis"
)

# SLIDE 2: Executive Summary
add_content_slide(
    "Executive Summary: Key Findings",
    [
        "\u2022 Market Leadership Reversal: Anthropic overtook OpenAI in enterprise (40% vs 27% LLM spending share)",
        "\u2022 DeepSeek Disruption: Proved frontier AI possible with 95% cost reduction ($6M vs $100M+ training)",
        "\u2022 Strategic Divergence: OpenAI dominates consumer (800M weekly users), Anthropic leads enterprise (85% B2B revenue)",
        "\u2022 Valuation Explosion: Combined valuations approaching $1 trillion across 4 companies",
        "\u2022 IPO Wave: Both OpenAI ($1T target) and Anthropic ($350B) preparing for 2026-27 public markets",
        "\u2022 The Scaling Challenge: 88% of organizations use AI, but only 33% scaling effectively"
    ]
)

# SLIDE 3: Market Overview
add_content_slide(
    "Global AI Market Overview 2025-2026",
    [
        "\u2022 Global AI Spending Growth:",
        "  2025: $1.5 trillion",
        "  2026: $2.5 trillion (67% YoY growth)",
        "",
        "\u2022 Generative AI Market:",
        "  2025: $37.89 billion",
        "  2026: $55.51 billion (46% growth)",
        "",
        "\u2022 Enterprise AI Spending: $37B in 2025 (3.2x YoY increase)",
        "\u2022 Key Trend: Adoption-to-Scale Gap",
        "  88% of organizations use AI",
        "  Only 33% successfully scaling across enterprise",
        "  ROI realization remains major challenge"
    ]
)

# SLIDE 4: Competitive Landscape - Market Share (with image)
add_image_slide(
    "Competitive Landscape: Market Share Evolution",
    "Visualizations/enterprise_llm_market_share.png",
    "Anthropic's dramatic rise from 12% (2023) to 40% (2025) in enterprise LLM spending"
)

# SLIDE 5: Consumer Market Comparison
add_image_slide(
    "Consumer Market: User Base Comparison",
    "Visualizations/consumer_market_users.png",
    "OpenAI leads with 800M WAU, followed by Google Gemini with 750M MAU"
)

# SLIDE 6: OpenAI - B2B & B2C Analysis
add_content_slide(
    "OpenAI: Market Position & Adoption",
    [
        "\u2022 B2C Dominance:",
        "  800M weekly active users (62.5% market share)",
        "  1.2-1.5B monthly active users",
        "  Converting free users to paid at 5-6% rate",
        "",
        "\u2022 B2B Challenges:",
        "  3M paying business users, 1M+ businesses using products",
        "  92% of Fortune 500 companies use OpenAI",
        "  Market share dropped from 50% (2023) to 27% (2025)",
        "",
        "\u2022 Key Strength: First-mover advantage in consumer AI",
        "\u2022 Strategic Focus: Consumer-first with enterprise expansion"
    ]
)

# SLIDE 7: OpenAI - Financial Analysis
add_content_slide(
    "OpenAI: Financial Performance & Outlook",
    [
        "\u2022 Revenue Trajectory:",
        "  2025: $13B revenue, $20B ARR",
        "  2026 Projected: $30B revenue (2.3x growth)",
        "  2030 Target: $200B annual revenue",
        "",
        "\u2022 Valuation & Funding:",
        "  Current: $300-500B valuation range",
        "  IPO Target: $1 trillion valuation (2026-27)",
        "  Series F: $41B raised in 2025",
        "",
        "\u2022 Cash Burn & Profitability:",
        "  2025: $8B cash burn",
        "  2026 Projected: $17B cash burn",
        "  Break-even: 2029, Profitability: 2030+"
    ]
)

# SLIDE 8: Anthropic - B2B & B2C Analysis
add_content_slide(
    "Anthropic: Enterprise-First Strategy",
    [
        "\u2022 Enterprise Leadership:",
        "  300K+ business customers (14.3% adoption rate)",
        "  40% of enterprise LLM spending (vs OpenAI's 27%)",
        "  85% of revenue from business customers",
        "",
        "\u2022 Claude Code Dominance:",
        "  $1B ARR in 6 months (20% of total revenue)",
        "  54% enterprise coding market share",
        "  Superior performance in knowledge work (finance, law)",
        "",
        "\u2022 Key Partnerships:",
        "  Deloitte: Hundreds of thousands of employees",
        "  Accenture: 30,000 professionals training",
        "  NASA: First AI-assisted Mars rover drive"
    ]
)

# SLIDE 9: Anthropic - Financial Analysis
add_content_slide(
    "Anthropic: Superior Unit Economics",
    [
        "\u2022 Revenue Growth:",
        "  End 2024: $1B ARR",
        "  End 2025: $9B annualized run-rate",
        "  2026 Projected: $20-26B",
        "  2028 Potential: $70B revenue",
        "",
        "\u2022 Valuation & IPO:",
        "  September 2025: $183B valuation",
        "  January 2026: $350B valuation",
        "  IPO Preparation: As early as 2026",
        "",
        "\u2022 Unit Economics Advantage:",
        "  $211 per monthly user (vs OpenAI's $25 per weekly user)",
        "  Positive free cash flow projected by 2027",
        "  $17B cash flow by 2028"
    ]
)

# SLIDE 10: Google Gemini - Market Position
add_content_slide(
    "Google Gemini: Ecosystem Advantage",
    [
        "\u2022 Rapid Market Share Growth:",
        "  750M monthly active users (surpassed Feb 2026)",
        "  Market share: 8.6% \u2192 18.2% in 6 months",
        "  46% U.S. enterprise adoption",
        "  84% U.S. developer adoption",
        "",
        "\u2022 Enterprise Traction:",
        "  27M enterprise users with Pro version",
        "  63% of usage from enterprise accounts",
        "",
        "\u2022 Competitive Advantages:",
        "  Deep ecosystem integration (Search, Workspace, Android)",
        "  1.5B users via AI Overviews in Search",
        "  30-50% lower API costs vs OpenAI",
        "  78% reduction in serving costs (2025)"
    ]
)

# SLIDE 11: Google Gemini - Financial Strength
add_content_slide(
    "Google Gemini: Financial Performance",
    [
        "\u2022 Revenue & Growth:",
        "  Alphabet 2025: $402.8B total revenue (first time over $400B)",
        "  Google Cloud Q4 2025: $17.6B (34% YoY growth)",
        "  Gemini-powered AI services driving Cloud growth",
        "",
        "\u2022 Massive Infrastructure Investment:",
        "  2026 Capital Expenditure: $175-185B for AI infrastructure",
        "  Cost efficiency: 78% reduction in serving answers (2025)",
        "",
        "\u2022 Strategic Position:",
        "  Leading in Europe (surpassing Microsoft Copilot)",
        "  Strong growth in India and Brazil",
        "  42% API market share (vs OpenAI's 28%)"
    ]
)

# SLIDE 12: DeepSeek - Market Disruption
add_content_slide(
    "DeepSeek: The Cost Revolution",
    [
        "\u2022 Rapid Consumer Growth:",
        "  125M monthly active users (doubled from 61M)",
        "  89% market share in China",
        "  #1 app in 57 countries",
        "  57.2M downloads by May 2025",
        "",
        "\u2022 Enterprise Adoption:",
        "  26,000+ enterprise accounts",
        "  5.7B API calls per month",
        "  58% of new AI startups cite DeepSeek in infrastructure",
        "",
        "\u2022 Revolutionary Cost Efficiency:",
        "  $6M model training vs $100M+ for competitors",
        "  $0.01 per query vs ChatGPT's $0.02",
        "  95% cost savings vs GPT-5",
        "  Open-source strategy (MIT license)"
    ]
)

# SLIDE 13: DeepSeek - Financial & Strategic Position
add_content_slide(
    "DeepSeek: Financial Profile & Strategy",
    [
        "\u2022 Funding & Valuation:",
        "  Total Funding: $1.1B across four rounds",
        "  Series C (Q1 2025): $520M (Sequoia, Lightspeed)",
        "  Current Valuation: $3.4B",
        "",
        "\u2022 Revenue:",
        "  Annual Run Rate: $220M (mid-2025)",
        "  Primary sources: API and enterprise services",
        "  Self-funded through parent hedge fund",
        "",
        "\u2022 Strategic Focus:",
        "  Geographic strength: Asia, Africa, Southeast Asia",
        "  Technical innovation: Mixture of Experts approach",
        "  Trained R1 model with only 2,048 GPUs",
        "  $75M committed for 2025 research grants"
    ]
)

# SLIDE 14: Comparative Analysis & Key Metrics
add_image_slide(
    "Comparative Analysis: Revenue & Valuation",
    "Visualizations/revenue_comparison.png",
    "OpenAI leads revenue, but Anthropic shows strongest growth trajectory"
)

# SLIDE 15: Geographic Distribution
add_image_slide(
    "Market Positioning: B2B vs B2C Strategy",
    "Visualizations/b2b_b2c_matrix.png",
    "Clear strategic divergence: OpenAI consumer-focused, Anthropic enterprise-first"
)

# SLIDE 16: Coding Market
add_image_slide(
    "Coding AI Market Dominance",
    "Visualizations/coding_market_share.png",
    "Anthropic's Claude Code captures 54% of enterprise coding market"
)

# SLIDE 17: Key Insights & Market Dynamics
add_content_slide(
    "Key Insights & Market Dynamics",
    [
        "\u2022 Leadership Reversal in Enterprise:",
        "  Anthropic overtakes OpenAI as enterprise leader (40% vs 27%)",
        "",
        "\u2022 Cost-Efficiency Revolution:",
        "  DeepSeek proves frontier AI doesn't require massive compute",
        "  Forcing industry-wide efficiency improvements",
        "",
        "\u2022 Strategic Divergence:",
        "  OpenAI: Consumer-first (75% revenue from subscriptions)",
        "  Anthropic: Enterprise-first (85% revenue from business)",
        "",
        "\u2022 The ROI Challenge:",
        "  Adoption \u2260 Value realization",
        "  Only 15% of AI leaders can tie AI to financial growth",
        "  Enterprise spending deferral predicted for 2026-27"
    ]
)

# SLIDE 18: Forward Outlook 2026-2027
add_content_slide(
    "Forward Outlook: 2026-2027",
    [
        "\u2022 IPO Wave:",
        "  OpenAI: $1T valuation target, H2 2026 filing likely",
        "  Anthropic: $350B valuation, 2026 IPO preparation",
        "",
        "\u2022 Market Consolidation:",
        "  Regional divergence: Western markets vs China",
        "  Neoclouds grabbing $20B revenue from hyperscalers",
        "  Efficiency becoming key differentiator over raw scale",
        "",
        "\u2022 Technology Trends:",
        "  Rise of agentic AI (40% of apps by 2026)",
        "  Multimodal capabilities becoming standard",
        "  Cost competition driving innovation",
        "",
        "\u2022 Competitive Dynamics:",
        "  OpenAI focusing on practical adoption",
        "  Anthropic scaling enterprise presence",
        "  Google leveraging ecosystem advantage",
        "  DeepSeek expanding beyond China"
    ]
)

# SLIDE 19: Funding Timeline
add_image_slide(
    "Funding & Valuation Timeline",
    "Visualizations/funding_timeline.png",
    "Unprecedented funding: OpenAI $41B + Anthropic $32.5B = 38% of total AI funding in 2025"
)

# SLIDE 20: Appendix - Sources & Reports
add_content_slide(
    "Data Sources & Downloaded Reports",
    [
        "\u2022 Primary Research Reports:",
        "  Stanford HAI AI Index Report 2025 (400+ pages)",
        "  IDC FutureScape 2025 GenAI Predictions",
        "  Global AI Report 2025",
        "  Marketing AI Institute Report 2025",
        "",
        "\u2022 Company Sources:",
        "  OpenAI, Anthropic, Google official announcements",
        "  Financial disclosures and press releases",
        "",
        "\u2022 Industry Analysis:",
        "  Gartner, Forrester, McKinsey, CB Insights",
        "  Menlo Ventures, Sacra, Deep Research Global",
        "  Ramp AI Index, Anthropic Economic Index",
        "",
        "\u2022 All reports available in AI_Market_Reports/ directory"
    ]
)

# Save presentation
output_file = "AI_Race_Analysis_2025-2026.pptx"
prs.save(output_file)
print(f"[SUCCESS] PowerPoint presentation created: {output_file}")
print(f"[SUCCESS] Total slides: {len(prs.slides)}")
print(f"[SUCCESS] File size: {os.path.getsize(output_file) / (1024*1024):.2f} MB")
