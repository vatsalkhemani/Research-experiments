import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from matplotlib.patches import Rectangle

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 11

# Data for visualizations

# 1. Enterprise LLM Market Share Evolution (2023-2026)
years = ['2023', '2025', '2026 (Proj)']
openai_share = [50, 27, 25]
anthropic_share = [12, 40, 45]
google_share = [7, 21, 22]
others_share = [31, 12, 8]

# 2. Consumer Market (MAU/WAU)
companies = ['OpenAI', 'Google Gemini', 'DeepSeek', 'Others']
user_counts = [800, 750, 125, 200]  # in millions

# 3. Coding Market Share
coding_companies = ['Anthropic\n(Claude Code)', 'OpenAI\n(Codex/ChatGPT)', 'GitHub\nCopilot', 'Others']
coding_share = [54, 21, 15, 10]

# 4. Revenue Comparison 2025-2026
revenue_companies = ['OpenAI', 'Anthropic', 'Google Cloud\n(AI portion)', 'DeepSeek']
revenue_2025 = [13, 9, 17.6, 0.22]  # in billions
revenue_2026_proj = [30, 22, 24, 0.5]  # in billions

# 5. Valuation Comparison
valuation_companies = ['OpenAI', 'Anthropic', 'DeepSeek']
valuations = [500, 350, 3.4]  # in billions

# 6. Geographic Distribution (DeepSeek China dominance)
regions = ['China', 'US', 'India', 'Europe', 'Others']
deepseek_geo = [89, 2, 4, 3, 2]

## Visualization 1: Enterprise LLM Market Share Evolution
fig, ax = plt.subplots(figsize=(14, 8))
x = np.arange(len(years))
width = 0.2

bars1 = ax.bar(x - 1.5*width, openai_share, width, label='OpenAI', color='#10a37f')
bars2 = ax.bar(x - 0.5*width, anthropic_share, width, label='Anthropic', color='#8e6f3e')
bars3 = ax.bar(x + 0.5*width, google_share, width, label='Google', color='#4285f4')
bars4 = ax.bar(x + 1.5*width, others_share, width, label='Others', color='#999999')

ax.set_xlabel('Year', fontsize=14, fontweight='bold')
ax.set_ylabel('Market Share (%)', fontsize=14, fontweight='bold')
ax.set_title('Enterprise LLM Market Share Evolution (2023-2026)', fontsize=16, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(years)
ax.legend(loc='upper right', fontsize=12)
ax.set_ylim(0, 60)

# Add value labels on bars
for bars in [bars1, bars2, bars3, bars4]:
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height}%',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('Visualizations/enterprise_llm_market_share.png', dpi=300, bbox_inches='tight')
print("[OK] Created: enterprise_llm_market_share.png")
plt.close()

## Visualization 2: Consumer Market (Weekly/Monthly Active Users)
fig, ax = plt.subplots(figsize=(12, 8))
colors = ['#10a37f', '#4285f4', '#ff6b6b', '#cccccc']
bars = ax.barh(companies, user_counts, color=colors)

ax.set_xlabel('Users (Millions)', fontsize=14, fontweight='bold')
ax.set_title('Consumer AI Market - Monthly/Weekly Active Users (2025-2026)', fontsize=16, fontweight='bold', pad=20)
ax.set_xlim(0, max(user_counts) * 1.2)

# Add value labels
for i, (bar, value) in enumerate(zip(bars, user_counts)):
    width = bar.get_width()
    label = f'{value}M'
    if i == 0:
        label += ' WAU'
    else:
        label += ' MAU'
    ax.text(width + 20, bar.get_y() + bar.get_height()/2, label,
            ha='left', va='center', fontsize=12, fontweight='bold')

plt.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig('Visualizations/consumer_market_users.png', dpi=300, bbox_inches='tight')
print("[OK] Created: consumer_market_users.png")
plt.close()

## Visualization 3: Coding Market Share
fig, ax = plt.subplots(figsize=(10, 10))
colors_pie = ['#8e6f3e', '#10a37f', '#6e5494', '#cccccc']
explode = (0.1, 0, 0, 0)  # Emphasize Anthropic

wedges, texts, autotexts = ax.pie(coding_share, explode=explode, labels=coding_companies, colors=colors_pie,
                                    autopct='%1.0f%%', startangle=90, textprops={'fontsize': 13, 'fontweight': 'bold'})

for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(14)
    autotext.set_fontweight('bold')

ax.set_title('Coding AI Market Share 2025', fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('Visualizations/coding_market_share.png', dpi=300, bbox_inches='tight')
print("[OK] Created: coding_market_share.png")
plt.close()

## Visualization 4: Revenue Comparison 2025-2026
fig, ax = plt.subplots(figsize=(14, 8))
x = np.arange(len(revenue_companies))
width = 0.35

bars1 = ax.bar(x - width/2, revenue_2025, width, label='2025', color='#4a90e2')
bars2 = ax.bar(x + width/2, revenue_2026_proj, width, label='2026 (Projected)', color='#e94e77')

ax.set_xlabel('Company', fontsize=14, fontweight='bold')
ax.set_ylabel('Revenue ($ Billions)', fontsize=14, fontweight='bold')
ax.set_title('Revenue Comparison: 2025 vs 2026 (Projected)', fontsize=16, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(revenue_companies)
ax.legend(fontsize=12)

# Add value labels
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        label = f'${height}B' if height >= 1 else f'${height*1000:.0f}M'
        ax.annotate(label,
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('Visualizations/revenue_comparison.png', dpi=300, bbox_inches='tight')
print("[OK] Created: revenue_comparison.png")
plt.close()

## Visualization 5: Valuation Comparison (2025-2026)
fig, ax = plt.subplots(figsize=(12, 8))
colors_val = ['#10a37f', '#8e6f3e', '#ff6b6b']
bars = ax.bar(valuation_companies, valuations, color=colors_val)

ax.set_ylabel('Valuation ($ Billions)', fontsize=14, fontweight='bold')
ax.set_title('Company Valuations 2025-2026', fontsize=16, fontweight='bold', pad=20)
ax.set_ylim(0, max(valuations) * 1.2)

# Add value labels
for bar in bars:
    height = bar.get_height()
    label = f'${height}B' if height >= 1 else f'${height*1000:.0f}M'
    ax.annotate(label,
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3),
                textcoords="offset points",
                ha='center', va='bottom', fontsize=12, fontweight='bold')

plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('Visualizations/valuation_comparison.png', dpi=300, bbox_inches='tight')
print("[OK] Created: valuation_comparison.png")
plt.close()

## Visualization 6: DeepSeek Geographic Distribution
fig, ax = plt.subplots(figsize=(10, 10))
colors_geo = ['#ff4757', '#3498db', '#2ecc71', '#f39c12', '#95a5a6']
explode = (0.15, 0, 0, 0, 0)  # Emphasize China

wedges, texts, autotexts = ax.pie(deepseek_geo, explode=explode, labels=regions, colors=colors_geo,
                                    autopct='%1.0f%%', startangle=90, textprops={'fontsize': 13, 'fontweight': 'bold'})

for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(14)
    autotext.set_fontweight('bold')

ax.set_title('DeepSeek Market Share by Region 2025', fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('Visualizations/deepseek_geographic_distribution.png', dpi=300, bbox_inches='tight')
print("[OK] Created: deepseek_geographic_distribution.png")
plt.close()

## Visualization 7: B2B vs B2C Strategy Matrix
fig, ax = plt.subplots(figsize=(12, 10))

# Data for positioning
# X-axis: B2C focus (user count in millions), Y-axis: B2B revenue % or enterprise focus score
companies_matrix = ['OpenAI', 'Anthropic', 'Google Gemini', 'DeepSeek']
b2c_users = [800, 50, 750, 125]  # Approximate MAU/WAU
b2b_focus = [25, 85, 60, 40]  # % of revenue from B2B or enterprise focus score

colors_matrix = ['#10a37f', '#8e6f3e', '#4285f4', '#ff6b6b']
sizes = [300, 300, 300, 200]  # Bubble sizes

scatter = ax.scatter(b2c_users, b2b_focus, s=sizes, c=colors_matrix, alpha=0.6, edgecolors='black', linewidth=2)

# Add labels for each company
for i, company in enumerate(companies_matrix):
    ax.annotate(company, (b2c_users[i], b2b_focus[i]),
                xytext=(10, 10), textcoords='offset points',
                fontsize=12, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor=colors_matrix[i], alpha=0.3))

ax.set_xlabel('Consumer Users (Millions MAU/WAU)', fontsize=14, fontweight='bold')
ax.set_ylabel('B2B Revenue Focus (%)', fontsize=14, fontweight='bold')
ax.set_title('B2B vs B2C Strategic Positioning 2025-2026', fontsize=16, fontweight='bold', pad=20)
ax.set_xlim(0, 900)
ax.set_ylim(0, 100)

# Add quadrant labels
ax.text(700, 90, 'B2B+B2C Leader', fontsize=11, style='italic', alpha=0.5)
ax.text(50, 90, 'Enterprise Focus', fontsize=11, style='italic', alpha=0.5)
ax.text(700, 10, 'Consumer Focus', fontsize=11, style='italic', alpha=0.5)
ax.text(50, 10, 'Emerging Players', fontsize=11, style='italic', alpha=0.5)

plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('Visualizations/b2b_b2c_matrix.png', dpi=300, bbox_inches='tight')
print("[OK] Created: b2b_b2c_matrix.png")
plt.close()

## Visualization 8: Funding/IPO Timeline
fig, ax = plt.subplots(figsize=(14, 8))

# Timeline data
timeline_companies = ['OpenAI', 'OpenAI', 'OpenAI', 'Anthropic', 'Anthropic', 'Anthropic', 'DeepSeek', 'DeepSeek']
timeline_events = ['$13B\n2024', '$41B\n2025', '$1T IPO\n2026-27 (Target)',
                   '$9B ARR\n2025', '$32.5B\n2025', '$350B\n2026-27 IPO',
                   '$1.1B\nFunding', '$220M\nARR 2025']
timeline_years = [2024, 2025, 2026.5, 2025, 2025, 2026.5, 2025, 2025]
timeline_values = [13, 41, 1000, 9, 32.5, 350, 1.1, 0.22]
colors_timeline = ['#10a37f', '#10a37f', '#10a37f', '#8e6f3e', '#8e6f3e', '#8e6f3e', '#ff6b6b', '#ff6b6b']

y_positions = []
for i, company in enumerate(timeline_companies):
    if company == 'OpenAI':
        y_positions.append(3)
    elif company == 'Anthropic':
        y_positions.append(2)
    else:  # DeepSeek
        y_positions.append(1)

scatter = ax.scatter(timeline_years, y_positions, s=[v*20 for v in timeline_values],
                    c=colors_timeline, alpha=0.6, edgecolors='black', linewidth=2)

# Add labels
for i, (x, y, event) in enumerate(zip(timeline_years, y_positions, timeline_events)):
    ax.annotate(event, (x, y), xytext=(0, 15), textcoords='offset points',
                ha='center', fontsize=9, fontweight='bold')

ax.set_xlabel('Year', fontsize=14, fontweight='bold')
ax.set_ylabel('')
ax.set_title('Funding & Valuation Timeline 2024-2027', fontsize=16, fontweight='bold', pad=20)
ax.set_xlim(2023.5, 2027)
ax.set_ylim(0.5, 3.5)
ax.set_yticks([1, 2, 3])
ax.set_yticklabels(['DeepSeek', 'Anthropic', 'OpenAI'], fontsize=13, fontweight='bold')
ax.set_xticks([2024, 2025, 2026, 2027])

plt.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig('Visualizations/funding_timeline.png', dpi=300, bbox_inches='tight')
print("[OK] Created: funding_timeline.png")
plt.close()

print("\n[SUCCESS] All visualizations created successfully!")
print(f"[SUCCESS] Total: 8 high-quality charts saved to Visualizations/ directory")
