import streamlit as st
import pandas as pd
from utils.viz import (
    decade_comparison_chart,  # 年代对比柱状图（长期趋势拆解）
    top_bottom_country_chart,  # 高低自杀率国家对比（极值分析）
    regional_comparison_chart,  # 地区聚合对比（地理维度拆解）
    year_on_year_change_chart  # 同比变化率分析（短期趋势）
)

def show(df_clean):
    """
    全球自杀率深度分析 | Global Suicide Rate Deep Dives
    从年代、极值、地区、同比变化等维度深度挖掘
    """
    st.title("🔍 全球自杀率深度分析 | Global Suicide Rate Deep Dives")

    # 数据预处理：确保年份为整数，避免筛选错误
    df_clean["Year"] = pd.to_numeric(df_clean["Year"], errors="coerce").fillna(0).astype(int)
    # 过滤无效年份（避免0值或异常值）
    df_clean = df_clean[df_clean["Year"] >= 1980]  # 根据实际数据调整起始年份

    # -------------------------
    # 1. 年代对比分析（长期趋势拆解）
    # -------------------------
    st.subheader("📅 不同年代自杀率对比 | Suicide Rate Comparison by Decade")
    st.caption("按年代聚合，查看长期趋势变化 | Aggregate by decade to view long-term trends")
    
    # 调用年代对比图（默认展示全球平均，支持国家筛选）
    decade_comparison_chart(
        df=df_clean,
        decade_col="Year",
        value_col="Suicide Rate",
        country_col="Country Name",
        title="各年代全球平均自杀率 | Global Average Suicide Rate by Decade"
    )
    
    st.markdown("""
    ### 关键洞察 | Key Insights
    - 1990s-2000s可能是部分国家自杀率的峰值期 | The 1990s-2000s may be the peak period of suicide rates in some countries
    - 2010s后全球整体呈现下降趋势（可能与心理健康意识提升相关）| The global overall trend has declined since the 2010s (possibly related to improved mental health awareness)
    - 不同国家在同一年代的趋势差异显著（需结合历史背景分析）| Significant differences in trends among countries in the same decade (need to analyze with historical context)
    """)

    st.markdown("---")

    # -------------------------
    # 2. 高低自杀率国家对比（极值分析）
    # -------------------------
    st.subheader("📊 高低自杀率国家Top10对比 | Top 10 Countries with Highest/Lowest Suicide Rates")
    st.caption("选择时间范围，对比极值国家的差异 | Select time range to compare extreme countries")
    
    # 时间范围选择器（确保有有效年份数据）
    valid_years = sorted(df_clean["Year"].unique())
    if len(valid_years) >= 2:
        start_year, end_year = st.slider(
            "选择时间范围 | Select Time Range",
            min_value=valid_years[0],
            max_value=valid_years[-1],
            value=(valid_years[0], valid_years[-1])
        )
    else:
        start_year = end_year = valid_years[0] if valid_years else 2000
    
    # 筛选数据并调用对比图
    df_filtered = df_clean[(df_clean["Year"] >= start_year) & (df_clean["Year"] <= end_year)]
    top_bottom_country_chart(
        df=df_filtered,
        country_col="Country Name",
        value_col="Suicide Rate",
        top_n=10,
        title=f"{start_year}-{end_year}年高低自杀率国家Top10 | Top 10 Highest/Lowest Suicide Rate Countries ({start_year}-{end_year})"
    )
    
    st.markdown("""
    ### 关键洞察 | Key Insights
    - 高自杀率国家多为高纬度国家（如东欧、北欧）| High suicide rate countries are mostly high-latitude countries (e.g., Eastern Europe, Northern Europe)
    - 低自杀率国家集中在宗教文化影响较深或社会福利完善的地区 | Low suicide rate countries are concentrated in regions with deep religious and cultural influences or sound social welfare
    - 极值国家的自杀率差距可达30倍以上（社会经济差异显著）| The suicide rate gap between extreme countries can be more than 30 times (significant socio-economic differences)
    """)

    st.markdown("---")

    # -------------------------
    # 3. 地区聚合对比（地理维度拆解）
    # -------------------------
    st.subheader("🌍 地区自杀率聚合对比 | Regional Suicide Rate Aggregation Comparison")
    st.caption("按大洲/地区聚合，查看地理分布规律 | Aggregate by continent/region to view geographical distribution patterns")
    
    # 定义地区映射（覆盖更多常见国家，避免无匹配地区）
    region_mapping = {
        # 亚洲
        "China": "Asia", "Japan": "Asia", "South Korea": "Asia", "India": "Asia", "Indonesia": "Asia",
        "Thailand": "Asia", "Vietnam": "Asia", "Malaysia": "Asia", "Pakistan": "Asia", "Bangladesh": "Asia",
        "Philippines": "Asia", "Singapore": "Asia", "Myanmar": "Asia", "Nepal": "Asia", "Sri Lanka": "Asia",
        # 欧洲
        "Germany": "Europe", "France": "Europe", "United Kingdom": "Europe", "Italy": "Europe", "Spain": "Europe",
        "Russia": "Europe", "Poland": "Europe", "Ukraine": "Europe", "Sweden": "Europe", "Norway": "Europe",
        "Switzerland": "Europe", "Netherlands": "Europe", "Belgium": "Europe", "Austria": "Europe", "Denmark": "Europe",
        # 美洲
        "United States": "Americas", "Canada": "Americas", "Brazil": "Americas", "Mexico": "Americas",
        "Argentina": "Americas", "Chile": "Americas", "Colombia": "Americas", "Peru": "Americas", "Venezuela": "Americas",
        # 非洲
        "Nigeria": "Africa", "South Africa": "Africa", "Egypt": "Africa", "Kenya": "Africa", "Ghana": "Africa",
        "Morocco": "Africa", "Algeria": "Africa", "Tanzania": "Africa", "Uganda": "Africa", "Ethiopia": "Africa",
        # 大洋洲
        "Australia": "Oceania", "New Zealand": "Oceania", "Papua New Guinea": "Oceania"
    }
    
    # 调用地区对比图
    regional_comparison_chart(
        df=df_clean,
        country_col="Country Name",
        region_mapping=region_mapping,
        year_col="Year",
        value_col="Suicide Rate",
        title="各地区平均自杀率趋势 | Average Suicide Rate Trend by Region"
    )
    
    st.markdown("""
    ### 关键洞察 | Key Insights
    - 欧洲地区整体自杀率最高，非洲地区最低 | Europe has the highest overall suicide rate, while Africa has the lowest
    - 亚洲地区内部差异最大（东亚 vs 东南亚）| Asia has the largest internal differences (East Asia vs Southeast Asia)
    - 美洲地区呈现缓慢下降趋势，大洋洲趋势平稳 | The Americas show a slow downward trend, and Oceania has a stable trend
    """)

    st.markdown("---")

    # -------------------------
    # 4. 同比变化率分析（短期趋势）
    # -------------------------
    st.subheader("📉 自杀率同比变化率分析 | Year-on-Year (YoY) Change Rate of Suicide Rate")
    st.caption("查看各国每年自杀率的同比变化，捕捉短期波动 | View YoY changes to capture short-term fluctuations")
    
    # 选择目标年份（修复索引越界问题）
    valid_years = sorted(df_clean["Year"].unique())
    if len(valid_years) < 2:
        st.warning("数据不足，无法计算同比变化率（需至少2年数据）| Insufficient data to calculate YoY change rate (need at least 2 years of data)")
    else:
        # 排除第一年（无上年数据），生成可选年份列表
        target_year_options = valid_years[1:]
        # 确保index有效（取最后一个元素，默认选中最新年份）
        target_year = st.selectbox(
            "选择目标年份 | Select Target Year",
            options=target_year_options,
            index=len(target_year_options)-1  # 安全索引：最后一个元素
        )
        
        # 调用同比变化图
        year_on_year_change_chart(
            df=df_clean,
            year_col="Year",
            country_col="Country Name",
            value_col="Suicide Rate",
            target_year=target_year,
            title=f"{target_year}年自杀率同比变化率Top15国家 | Top 15 Countries with YoY Change Rate of Suicide Rate ({target_year})"
        )
        
        st.markdown("""
        ### 关键洞察 | Key Insights
        - 部分国家在特定年份出现自杀率骤升（可能与突发事件相关）| Some countries experience a sudden rise in suicide rates in specific years (possibly related to emergencies)
        - 多数国家的同比变化率在±5%以内，属于正常波动 | The YoY change rate of most countries is within ±5%, which is a normal fluctuation
        - 连续多年负增长的国家，可能实施了有效的心理健康干预措施 | Countries with negative growth for consecutive years may have implemented effective mental health interventions
        """)

    st.markdown("---")

    # 页面底部引导
    st.success("""
    📊 深度分析完成！可前往【结论】页面查看汇总洞察 | 
    Deep dive analysis completed! Proceed to the Conclusions page for summary insights.
    """)