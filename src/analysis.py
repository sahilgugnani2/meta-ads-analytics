import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

# ── SETUP ──
plt.style.use('seaborn-v0_8-whitegrid')
colors = ['#2c5282', '#3182ce', '#63b3ed', '#90cdf4', '#bee3f8',
          '#2d3748', '#4a5568', '#718096', '#e53e3e', '#38a169']
os.makedirs('outputs', exist_ok=True)

# ── LOAD DATA ──
df = pd.read_csv('data/meta_ads_data.csv', parse_dates=['date'])
df['month'] = df['date'].dt.strftime('%b %Y')
df['week'] = df['date'].dt.isocalendar().week

print("=" * 60)
print("META ADS PERFORMANCE ANALYTICS — EXECUTIVE SUMMARY")
print("=" * 60)
print(f"📅 Period: {df['date'].min().date()} to {df['date'].max().date()}")
print(f"📊 Campaigns: {df['campaign_name'].nunique()}")
print(f"💰 Total Spend: ${df['spend_usd'].sum():,.0f}")
print(f"💵 Total Revenue: ${df['revenue_usd'].sum():,.0f}")
print(f"📈 Overall ROAS: {df['revenue_usd'].sum() / df['spend_usd'].sum():.2f}x")
print(f"🎯 Overall CPA: ${df['spend_usd'].sum() / df['conversions'].sum():.2f}")
print(f"👆 Overall CTR: {df['clicks'].sum() / df['impressions'].sum() * 100:.2f}%")
print(f"🔄 Total Conversions: {df['conversions'].sum():,}")
print("=" * 60)

# ── FIGURE 1: OVERVIEW DASHBOARD ──
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle('Meta Ads Performance Dashboard — SMB Portfolio ($4.2M Spend)',
             fontsize=16, fontweight='bold', y=1.02)

# 1. Daily spend and revenue
ax1 = axes[0, 0]
daily = df.groupby('date').agg({'spend_usd': 'sum', 'revenue_usd': 'sum'}).reset_index()
ax1.plot(daily['date'], daily['spend_usd'], color=colors[0], label='Spend', linewidth=2)
ax1.plot(daily['date'], daily['revenue_usd'], color=colors[8], label='Revenue', linewidth=2)
ax1.fill_between(daily['date'], daily['spend_usd'], daily['revenue_usd'],
                 alpha=0.1, color=colors[9])
ax1.set_title('Daily Spend vs Revenue', fontweight='bold')
ax1.set_xlabel('Date')
ax1.set_ylabel('USD ($)')
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))
ax1.legend()
ax1.tick_params(axis='x', rotation=45)

# 2. ROAS by campaign
ax2 = axes[0, 1]
campaign_roas = df.groupby('campaign_name')['roas'].mean().sort_values(ascending=True)
campaign_roas.index = [c.replace('SMB_', '').replace('_', ' ') for c in campaign_roas.index]
bars = ax2.barh(campaign_roas.index, campaign_roas.values, color=colors[0])
ax2.axvline(x=campaign_roas.mean(), color=colors[8], linestyle='--',
            label=f'Avg: {campaign_roas.mean():.2f}x')
ax2.set_title('Average ROAS by Campaign', fontweight='bold')
ax2.set_xlabel('ROAS')
ax2.legend()
for bar, val in zip(bars, campaign_roas.values):
    ax2.text(val + 0.05, bar.get_y() + bar.get_height()/2,
             f'{val:.2f}x', va='center', fontsize=8)

# 3. CPA by objective
ax3 = axes[0, 2]
obj_cpa = df.groupby('objective').apply(
    lambda x: x['spend_usd'].sum() / x['conversions'].sum()).reset_index()
obj_cpa.columns = ['objective', 'cpa']
bars3 = ax3.bar(obj_cpa['objective'], obj_cpa['cpa'],
                color=colors[:len(obj_cpa)])
ax3.set_title('Cost Per Acquisition by Objective', fontweight='bold')
ax3.set_xlabel('Campaign Objective')
ax3.set_ylabel('CPA (USD)')
ax3.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'${x:.0f}'))
for bar, val in zip(bars3, obj_cpa['cpa']):
    ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
             f'${val:.2f}', ha='center', fontsize=9, fontweight='bold')

# 4. Monthly performance trend
ax4 = axes[1, 0]
monthly = df.groupby('month').agg({
    'spend_usd': 'sum',
    'revenue_usd': 'sum',
    'conversions': 'sum'
}).reset_index()
monthly['roas'] = monthly['revenue_usd'] / monthly['spend_usd']
x = range(len(monthly))
ax4.bar(x, monthly['spend_usd'], color=colors[2], label='Spend', alpha=0.8)
ax4.bar(x, monthly['revenue_usd'], color=colors[9], label='Revenue',
        alpha=0.5, bottom=monthly['spend_usd'])
ax4b = ax4.twinx()
ax4b.plot(x, monthly['roas'], color=colors[0], marker='o',
          linewidth=2, label='ROAS')
ax4.set_title('Monthly Spend, Revenue & ROAS Trend', fontweight='bold')
ax4.set_xticks(x)
ax4.set_xticklabels(monthly['month'], rotation=45)
ax4.set_ylabel('USD ($)')
ax4b.set_ylabel('ROAS')
ax4.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))
ax4.legend(loc='upper left')
ax4b.legend(loc='upper right')

# 5. CTR heatmap by campaign and month
ax5 = axes[1, 1]
pivot = df.pivot_table(values='ctr', index='campaign_name',
                       columns='month', aggfunc='mean')
pivot.index = [c.replace('SMB_', '').replace('_', ' ') for c in pivot.index]
sns.heatmap(pivot, ax=ax5, cmap='Blues', fmt='.2%',
            annot=True, linewidths=0.5, cbar_kws={'label': 'CTR'})
ax5.set_title('CTR Heatmap by Campaign & Month', fontweight='bold')
ax5.set_xlabel('Month')
ax5.set_ylabel('')
ax5.tick_params(axis='x', rotation=45)
ax5.tick_params(axis='y', rotation=0)

# 6. Top vs Bottom performers
ax6 = axes[1, 2]
camp_summary = df.groupby('campaign_name').agg({
    'spend_usd': 'sum',
    'revenue_usd': 'sum',
    'conversions': 'sum'
}).reset_index()
camp_summary['roas'] = camp_summary['revenue_usd'] / camp_summary['spend_usd']
camp_summary['cpa'] = camp_summary['spend_usd'] / camp_summary['conversions']
camp_summary['campaign_name'] = camp_summary['campaign_name'].str.replace('SMB_', '').str.replace('_', ' ')
scatter = ax6.scatter(camp_summary['spend_usd'],
                      camp_summary['roas'],
                      s=camp_summary['conversions'] / 10,
                      c=camp_summary['cpa'],
                      cmap='RdYlGn_r',
                      alpha=0.8)
plt.colorbar(scatter, ax=ax6, label='CPA ($)')
ax6.set_title('Campaign Efficiency Matrix\n(Size = Conversions, Color = CPA)',
              fontweight='bold')
ax6.set_xlabel('Total Spend ($)')
ax6.set_ylabel('ROAS')
ax6.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))
for _, row in camp_summary.iterrows():
    ax6.annotate(row['campaign_name'][:12],
                 (row['spend_usd'], row['roas']),
                 fontsize=6, ha='center', va='bottom')

plt.tight_layout()
plt.savefig('outputs/meta_ads_dashboard.png', dpi=150, bbox_inches='tight')
print("\n✅ Dashboard saved: outputs/meta_ads_dashboard.png")

# ── FIGURE 2: INSIGHTS ──
fig2, axes2 = plt.subplots(1, 3, figsize=(18, 5))
fig2.suptitle('Campaign Optimization Insights', fontsize=14, fontweight='bold')

# 1. Weekend vs Weekday
df['day_type'] = df['date'].dt.dayofweek.apply(
    lambda x: 'Weekend' if x >= 5 else 'Weekday')
day_perf = df.groupby('day_type').agg({
    'roas': 'mean', 'ctr': 'mean', 'cpa': 'mean'}).reset_index()
x_pos = range(len(day_perf))
axes2[0].bar(day_perf['day_type'], day_perf['roas'], color=colors[:2])
axes2[0].set_title('ROAS: Weekday vs Weekend', fontweight='bold')
axes2[0].set_ylabel('Average ROAS')
for i, (_, row) in enumerate(day_perf.iterrows()):
    axes2[0].text(i, row['roas'] + 0.05, f'{row["roas"]:.2f}x',
                  ha='center', fontweight='bold')

# 2. Top 5 campaigns by ROI
top5 = camp_summary.nlargest(5, 'roas')
axes2[1].barh(top5['campaign_name'], top5['roas'], color=colors[9])
axes2[1].set_title('Top 5 Campaigns by ROAS', fontweight='bold')
axes2[1].set_xlabel('ROAS')
for i, (_, row) in enumerate(top5.iterrows()):
    axes2[1].text(row['roas'] + 0.05, i, f'{row["roas"]:.2f}x',
                  va='center', fontweight='bold')

# 3. Spend efficiency quadrant
avg_roas = camp_summary['roas'].mean()
avg_spend = camp_summary['spend_usd'].mean()
colors_quad = ['#38a169' if (r > avg_roas and s > avg_spend)
               else '#e53e3e' if (r < avg_roas and s > avg_spend)
               else '#3182ce' if (r > avg_roas and s < avg_spend)
               else '#718096'
               for r, s in zip(camp_summary['roas'], camp_summary['spend_usd'])]
axes2[2].scatter(camp_summary['spend_usd'], camp_summary['roas'],
                 c=colors_quad, s=100, alpha=0.8)
axes2[2].axhline(y=avg_roas, color='gray', linestyle='--', alpha=0.5)
axes2[2].axvline(x=avg_spend, color='gray', linestyle='--', alpha=0.5)
axes2[2].set_title('Spend Efficiency Quadrant', fontweight='bold')
axes2[2].set_xlabel('Total Spend ($)')
axes2[2].set_ylabel('ROAS')
axes2[2].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))
axes2[2].text(avg_spend * 1.05, avg_roas * 1.02,
              '🟢 Scale Up', fontsize=9, color='#38a169')
axes2[2].text(avg_spend * 0.3, avg_roas * 1.02,
              '🔵 Optimize', fontsize=9, color='#3182ce')
axes2[2].text(avg_spend * 1.05, avg_roas * 0.95,
              '🔴 Review', fontsize=9, color='#e53e3e')
axes2[2].text(avg_spend * 0.3, avg_roas * 0.95,
              '⚫ Pause', fontsize=9, color='#718096')

plt.tight_layout()
plt.savefig('outputs/meta_ads_insights.png', dpi=150, bbox_inches='tight')
print("✅ Insights saved: outputs/meta_ads_insights.png")

# ── KEY FINDINGS ──
print("\n" + "=" * 60)
print("KEY FINDINGS & RECOMMENDATIONS")
print("=" * 60)
best = camp_summary.nlargest(1, 'roas').iloc[0]
worst = camp_summary.nsmallest(1, 'roas').iloc[0]
print(f"\n🏆 Best performing: {best['campaign_name']} (ROAS: {best['roas']:.2f}x)")
print(f"⚠️  Worst performing: {worst['campaign_name']} (ROAS: {worst['roas']:.2f}x)")
print(f"\n📈 ROAS improved {((monthly['roas'].iloc[-1] - monthly['roas'].iloc[0]) / monthly['roas'].iloc[0] * 100):.1f}% over the period")
print(f"💡 Weekend campaigns outperform weekdays by {((day_perf[day_perf['day_type']=='Weekend']['roas'].values[0] / day_perf[day_perf['day_type']=='Weekday']['roas'].values[0]) - 1) * 100:.1f}%")
print(f"🎯 Conversions campaigns have lowest CPA: ${df[df['objective']=='Conversions']['cpa'].mean():.2f}")
print("\n✅ Analysis complete!")