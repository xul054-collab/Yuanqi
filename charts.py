import pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for p in ['/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc']:
    fm.fontManager.addfont(p)
plt.rcParams.update({'font.family':'Noto Sans CJK JP','font.size':10,'axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#999','axes.labelcolor':'#444','xtick.color':'#444','ytick.color':'#444','axes.unicode_minus':False})
B='#257de0'; G='#b8b8b8'; O='#f47230'; T='#191919'
def save(fig,name): fig.tight_layout(); fig.savefig(f'charts/{name}.png',dpi=220); plt.close(fig)
d=lambda n: pd.read_csv(f'data/{n}.csv')

# 1 industry growth
df=d('industry_growth'); fig,ax=plt.subplots(figsize=(4.2,2.6))
x=['2019','2024','2025','2026E']; ax.plot(x,df.beverage_output_growth_pct,color=B,lw=2,marker='o',ms=6)
ax.axhline(0,color='#999',lw=0.8)
for xi,v in zip(x,df.beverage_output_growth_pct): ax.annotate(f'{v:+.1f}%',(xi,v),textcoords='offset points',xytext=(0,8 if v>0 else -15),ha='center',color=T,fontsize=9)
ax.set_ylim(-3,9.5); ax.set_ylabel('饮料产量累计增速（%）'); ax.grid(axis='y',color='#eee'); ax.set_title('饮料产量增速逐年回落',fontsize=10.5,loc='left',color=T)
save(fig,'c1_industry')

# 2 category share change
df=d('category_share'); fig,ax=plt.subplots(figsize=(4.2,2.6))
y=range(len(df))[::-1]
for yi,(c,a,b) in zip(y,df[['category','share_2019_pct','share_2026sep_pct']].values):
    col=B if b>a else O
    ax.plot([a,b],[yi,yi],color='#ddd',lw=3,zorder=1)
    ax.scatter([a],[yi],color=G,s=40,zorder=2); ax.scatter([b],[yi],color=col,s=50,zorder=3)
    ax.text(max(a,b)+0.6,yi,f'{a:.1f}% → {b:.1f}%',va='center',fontsize=8.5,color=T)
ax.set_yticks(list(y)); ax.set_yticklabels(df.category); ax.set_xlim(4,31); ax.set_xlabel('占饮料销售额份额（%）')
ax.set_title('品类份额：2019（灰）→ 2026年9月',fontsize=10.5,loc='left',color=T)
save(fig,'c2_category')

# 3 yqsl share
df=d('yqsl_share'); fig,ax=plt.subplots(figsize=(4.2,2.6))
x=['2023','2024','2025','2026.9']; ax.bar(x,df.share_pct,color=B,width=0.55)
for xi,v in zip(x,df.share_pct): ax.text(xi,v+0.04,f'{v:.2f}%',ha='center',fontsize=9,color=T)
ax.set_ylim(0,2.7); ax.set_ylabel('线下饮料销售额份额（%）'); ax.set_title('元气森林份额仍在升，但增幅收窄',fontsize=10.5,loc='left',color=T)
save(fig,'c3_share')

# 4 category vs yqsl 2026
df=d('category_vs_yqsl_2026'); fig,ax=plt.subplots(figsize=(4.2,2.6))
import numpy as np; i=np.arange(len(df)); w=0.36
ax.barh(i+w/2,df.category_growth_pct,height=w,color=G,label='品类整体')
ax.barh(i-w/2,df.yqsl_growth_pct,height=w,color=B,label='元气森林对应产品')
for k,(a,b) in enumerate(df[['category_growth_pct','yqsl_growth_pct']].values):
    ax.text(a-0.6 if a<0 else a+0.6,k+w/2,f'{a:+.1f}%',va='center',ha='right' if a<0 else 'left',fontsize=8.5,color=T)
    ax.text(b-0.6 if b<0 else b+0.6,k-w/2,f'{b:+.1f}%',va='center',ha='right' if b<0 else 'left',fontsize=8.5,color=T)
ax.set_yticks(i); ax.set_yticklabels(df.category); ax.invert_yaxis(); ax.axvline(0,color='#999',lw=0.8)
ax.set_xlim(-22,27); ax.set_xlabel('2026年1-9月同比（%）'); ax.legend(frameon=False,fontsize=8,loc='lower right')
ax.set_title('品类下滑中，元气森林相对跑赢',fontsize=10.5,loc='left',color=T)
save(fig,'c4_vs_category')

# 5 product line growth 2025
df=d('yqsl_line_growth_2025').iloc[::-1]; fig,ax=plt.subplots(figsize=(4.2,2.6))
cols=[G if n=='公司整体' else B for n in df.product_line]
ax.barh(df.product_line,df.growth_pct,color=cols,height=0.55)
for n,v in zip(df.product_line,df.growth_pct): ax.text(v+2,n,f'+{v}%',va='center',fontsize=8.5,color=T)
ax.set_xlim(0,150); ax.set_xlabel('2025年同比增速（%）'); ax.set_title('2025年各产品线增速',fontsize=10.5,loc='left',color=T)
save(fig,'c5_lines')

# 6 electrolyte share
df=d('electrolyte_share_1h2025').iloc[::-1]; fig,ax=plt.subplots(figsize=(4.2,2.6))
cols=[B if '外星人' in n else G for n in df.brand]
ax.barh(df.brand,df.share_pct,color=cols,height=0.55)
for n,v in zip(df.brand,df.share_pct): ax.text(v+1,n,f'{v:.1f}%',va='center',fontsize=8.5,color=T)
ax.set_xlim(0,58); ax.set_xlabel('2025年上半年销售额份额（%）'); ax.set_title('电解质水：前两名合计约79%',fontsize=10.5,loc='left',color=T)
save(fig,'c6_electrolyte')

# 7 nongfu tea
df=d('nongfu_tea_revenue'); fig,ax=plt.subplots(figsize=(4.2,2.6))
ax.bar(df.year.astype(str),df.tea_revenue_100m,color=G,width=0.55)
for x,v in zip(df.year.astype(str),df.tea_revenue_100m): ax.text(x,v+4,f'{v:.0f}亿',ha='center',fontsize=9,color=T)
ax.set_ylim(0,250); ax.set_ylabel('茶饮料收入（亿元）'); ax.set_title('农夫山泉茶饮料收入（东方树叶为主）',fontsize=10.5,loc='left',color=T)
save(fig,'c7_nongfu')

# 8 channel structure
df=d('channel_structure_2026h1').iloc[::-1]; fig,ax=plt.subplots(figsize=(4.2,2.6))
ax.barh(df.channel,df.share_pct,color=G,height=0.55)
ax.barh(['食杂店'],[45.6],color=B,height=0.55)
for n,v in zip(df.channel,df.share_pct): ax.text(v+1,n,f'{v:.1f}%',va='center',fontsize=8.5,color=T)
ax.set_xlim(0,55); ax.set_xlabel('占包装饮料全渠道销售额（%）'); ax.set_title('食杂店仍是第一渠道（截至2026年6月）',fontsize=10.5,loc='left',color=T)
save(fig,'c8_channel')
