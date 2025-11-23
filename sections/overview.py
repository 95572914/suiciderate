import streamlit as st
import pandas as pd
from utils.viz import (
    trend_line_chart,  # 自杀率时间趋势线图
    country_bar_chart,  # 国家自杀率对比柱状图
    suicide_rate_distribution,  # 自杀率分布直方图
    global_choropleth_map  # 全球自杀率地图（可选，增强可视化）
)

def show(df_clean, tables):
    """
    全球自杀率总览页面 | Global Suicide Rate Dashboard Overview
    展示核心KPI、时间趋势、国家对比和分布特征
    """
    st.title("🌍 全球自杀率总览 | Global Suicide Rate Dashboard Overview")

    # -------------------------
    # 核心KPI卡片（中英双语）
    # -------------------------
    st.subheader("📊 核心指标 | Key Performance Indicators")
    c1, c2, c3, c4 = st.columns(4)
    
    # 从tables中提取KPI（tables需提前在app.py中构建，见下文说明）
    kpi = tables["kpi"]
    with c1:
        st.metric("平均自杀率 | Avg Suicide Rate", f"{kpi['avg_suicide_rate']:.2f}", "每10万人 | per 100k")
    with c2:
        st.metric("最高自杀率 | Max Suicide Rate", f"{kpi['max_suicide_rate']:.2f}", "每10万人 | per 100k")
    with c3:
        st.metric("覆盖国家数 | Total Countries", kpi["total_countries"])
    with c4:
        st.metric("时间跨度 | Time Span", f"{kpi['min_year']} - {kpi['max_year']}")

    st.markdown("---")

    # -------------------------
    # 时间趋势分析（线图）
    # -------------------------
    st.subheader("📈 全球自杀率时间趋势 | Global Suicide Rate Trend Over Time")
    st.caption("选择国家查看趋势对比 | Select countries to compare trends")
    
    # 国家选择器（默认选中前5个国家）
    all_countries = df_clean["Country Name"].unique()
    selected_countries = st.multiselect(
        "选择国家 | Select Countries",
        options=sorted(all_countries),
        default=sorted(all_countries)[:5]  # 默认选中前5个国家
    )
    
    # 调用线图函数
    if selected_countries:
        trend_line_chart(
            df=df_clean[df_clean["Country Name"].isin(selected_countries)],
            x_col="Year",
            y_col="Suicide Rate",
            color_col="Country Name",
            title="自杀率时间趋势（1980-2023）| Suicide Rate Trend (1980-2023)"
        )
    
    # 趋势洞察（中英双语）
    st.markdown("""
    ### 趋势洞察 | Trend Insights
    - 部分国家自杀率呈现下降趋势（可能与心理健康服务完善相关）| Some countries show a downward trend (possibly related to improved mental health services)
    - 少数国家存在波动上升（需结合社会经济因素分析）| A few countries show fluctuating upward trends (need to analyze with socio-economic factors)
    - 全球整体趋势趋于平稳，未出现极端波动 | The global overall trend is stable with no extreme fluctuations
    """)

    st.markdown("---")

    # -------------------------
    # 国家对比分析（柱状图）
    # -------------------------
    st.subheader("🏳️ 国家自杀率对比 | Suicide Rate Comparison by Country")
    st.caption("选择年份查看该年各国自杀率排名 | Select a year to view national suicide rate rankings")
    
    # 年份选择器（默认选中最新年份）
    years = sorted(df_clean["Year"].unique())
    selected_year = st.selectbox("选择年份 | Select Year", options=years, index=len(years)-1)
    
    # 调用柱状图函数（展示Top 15国家，可调整）
    country_bar_chart(
        df=df_clean[df_clean["Year"] == selected_year],
        x_col="Country Name",
        y_col="Suicide Rate",
        top_n=15,  # 展示排名前15的国家
        title=f"{selected_year}年自杀率Top15国家 | Top 15 Countries by Suicide Rate ({selected_year})"
    )
    
    # 国家对比洞察
    st.markdown("""
    ### 国家对比洞察 | Country Comparison Insights
    - 高自杀率国家多集中在欧洲、东欧及东亚部分地区 | High suicide rate countries are mostly concentrated in Europe, Eastern Europe and parts of East Asia
    - 低自杀率国家多为南美、非洲及中东国家 | Low suicide rate countries are mostly in South America, Africa and the Middle East
    - 国家间自杀率差异显著（最高值可达最低值的10倍以上）| Significant differences in suicide rates between countries (the highest can be more than 10 times the lowest)
    """)

    st.markdown("---")

    # -------------------------
    # 自杀率分布特征（直方图）
    # -------------------------
    st.subheader("📊 自杀率分布特征 | Suicide Rate Distribution")
    st.caption("查看全球自杀率的分布规律 | View the distribution pattern of global suicide rates")
    
    # 调用直方图函数
    suicide_rate_distribution(
        df=df_clean,
        col="Suicide Rate",
        bins=30,
        title="全球自杀率分布（每10万人）| Global Suicide Rate Distribution (per 100k Population)"
    )
    
    # 分布洞察
    st.markdown("""
    ### 分布洞察 | Distribution Insights
    - 全球自杀率呈现右偏分布（多数国家集中在低-中等区间）| Global suicide rates show a right-skewed distribution (most countries are concentrated in the low-medium range)
    - 自杀率在5-15/10万人区间最为密集 | Suicide rates are most concentrated in the 5-15 per 100k population range
    - 高自杀率（>30/10万人）的国家占比极少 | Countries with high suicide rates (>30 per 100k population) are extremely rare
    """)

    st.markdown("---")

    # -------------------------
    # 全球地图可视化（可选，增强地域感知）
    # -------------------------
    st.subheader("🗺️ 全球自杀率地图 | Global Suicide Rate Map")
    st.caption("直观查看各国自杀率地理分布 | Intuitively view the geographical distribution of suicide rates by country")
    
    # 选择地图展示的年份
    map_year = st.selectbox("选择地图年份 | Select Year for Map", options=years, index=len(years)-1)
    map_data = df_clean[df_clean["Year"] == map_year]
    
    # 调用地图函数
    global_choropleth_map(
        df=map_data,
        country_code_col="Country Code",  # ISO国家代码（适配地图）
        value_col="Suicide Rate",
        title=f"{map_year}年全球自杀率地图 | Global Suicide Rate Map ({map_year})"
    )