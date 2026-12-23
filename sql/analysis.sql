-- 1. 元气森林线下销售额份额：每期变化（窗口函数 LAG）
SELECT period,
       share_pct,
       ROUND(share_pct - LAG(share_pct) OVER (ORDER BY period), 2) AS chg_pp,
       ROUND(100.0 * (share_pct / LAG(share_pct) OVER (ORDER BY period) - 1), 1) AS rel_growth_pct
FROM yqsl_share;

-- 2. 品类与元气森林的增速差（跑赢品类多少个百分点）
SELECT category,
       category_growth_pct,
       yqsl_growth_pct,
       ROUND(yqsl_growth_pct - category_growth_pct, 1) AS outperform_pp
FROM category_vs_yqsl_2026
ORDER BY outperform_pp DESC;

-- 3. 品类结构变化（2019 → 2026年9月）
SELECT category,
       share_2019_pct,
       share_2026sep_pct,
       ROUND(share_2026sep_pct - share_2019_pct, 1) AS chg_pp
FROM category_share
ORDER BY chg_pp DESC;

-- 4. 农夫山泉茶饮料收入同比（子查询取上一年）
SELECT t.year,
       t.tea_revenue_100m,
       ROUND(100.0 * (t.tea_revenue_100m /
             (SELECT p.tea_revenue_100m FROM nongfu_tea_revenue p WHERE p.year = t.year - 1) - 1), 1) AS yoy_pct
FROM nongfu_tea_revenue t;

-- 5. 电解质水头部集中度（前两名合计）
SELECT ROUND(SUM(share_pct), 2) AS cr2_pct
FROM (SELECT share_pct FROM electrolyte_share_1h2025
      WHERE brand <> '其他' ORDER BY share_pct DESC LIMIT 2);
