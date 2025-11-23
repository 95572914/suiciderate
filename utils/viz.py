import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# -------------------------
# 基础分析图表函数
# -------------------------
def trend_line_chart(df: pd.DataFrame, x_col: str, y_col: str, color_col: str, title: str) -> None:
    """
    时间趋势线图 | Time Trend Line Chart
    展示多个国家的自杀率随时间变化趋势
    """
    fig = px.line(
        df,
        x=x_col,
        y=y_col,
        color=color_col,
        title=title,
        labels={
            x_col: "年份 | Year",
            y_col: "自杀率（每10万人）| Suicide Rate (per 100k)",
            color_col: "国家 | Country"
        },
        hover_data={
            x_col: ":d",  # 年份整数显示
            y_col: ":,.2f",  # 自杀率保留2位小数
            color_col: True
        },
        template="plotly_white"
    )
    
    # 美化配置
    fig.update_layout(
        xaxis_title="年份 | Year",
        yaxis_title="自杀率（每10万人）| Suicide Rate (per 100k)",
        hovermode="x unified",  # 同一年份数据统一hover
        legend_title="国家 | Country",
        legend=dict(orientation="h", yanchor="bottom", y=-0.3, xanchor="center", x=0.5)
    )
    
    # 添加平均趋势线（可选）
    df_avg = df.groupby(x_col)[y_col].mean().reset_index()
    fig.add_trace(
        go.Scatter(
            x=df_avg[x_col],
            y=df_avg[y_col],
            mode="lines",
            name="全球平均 | Global Average",
            line=dict(color="red", dash="dash", width=2)
        )
    )
    
    st.plotly_chart(fig, use_container_width=True)

def country_bar_chart(df: pd.DataFrame, x_col: str, y_col: str, top_n: int, title: str) -> None:
    """
    国家对比柱状图 | Country Comparison Bar Chart
    展示指定年份自杀率Top N国家（降序排列）
    """
    # 按自杀率降序排序，取Top N
    df_sorted = df.sort_values(by=y_col, ascending=False).head(top_n)
    
    fig = px.bar(
        df_sorted,
        x=x_col,
        y=y_col,
        title=title,
        labels={
            x_col: "国家 | Country",
            y_col: "自杀率（每10万人）| Suicide Rate (per 100k)"
        },
        color=y_col,
        color_continuous_scale=px.colors.sequential.Reds,  # 红色渐变（数值越高颜色越深）
        hover_data={
            x_col: True,
            y_col: ":,.2f"
        },
        template="plotly_white"
    )
    
    # 美化配置
    fig.update_layout(
        xaxis_title="国家 | Country",
        yaxis_title="自杀率（每10万人）| Suicide Rate (per 100k)",
        coloraxis_colorbar_title="自杀率 | Suicide Rate",
        xaxis_tickangle=-45  # 国家名旋转45度，避免重叠
    )
    
    st.plotly_chart(fig, use_container_width=True)

def suicide_rate_distribution(df: pd.DataFrame, col: str, bins: int, title: str) -> None:
    """
    自杀率分布直方图 | Suicide Rate Distribution Histogram
    展示自杀率的分布特征（含统计信息）
    """
    # 计算统计指标
    mean_val = df[col].mean()
    median_val = df[col].median()
    
    fig = px.histogram(
        df,
        x=col,
        nbins=bins,
        title=title,
        labels={col: "自杀率（每10万人）| Suicide Rate (per 100k)"},
        color_discrete_sequence=["#1f77b4"],
        opacity=0.7,
        template="plotly_white"
    )
    
    # 添加均值线和中位数线
    fig.add_vline(
        x=mean_val,
        line_dash="dash",
        line_color="red",
        annotation_text=f"均值: {mean_val:.2f} | Mean",
        annotation_position="top right"
    )
    fig.add_vline(
        x=median_val,
        line_dash="dash",
        line_color="orange",
        annotation_text=f"中位数: {median_val:.2f} | Median",
        annotation_position="bottom right"
    )
    
    # 美化配置
    fig.update_layout(
        xaxis_title="自杀率（每10万人）| Suicide Rate (per 100k)",
        yaxis_title="国家数量 | Number of Countries",
        hovermode="x"
    )
    
    st.plotly_chart(fig, use_container_width=True)

def global_choropleth_map(df: pd.DataFrame, country_code_col: str, value_col: str, title: str) -> None:
    """
    全球自杀率地图 | Global Suicide Rate Choropleth Map
    直观展示各国自杀率的地理分布（依赖ISO国家代码）
    """
    # 使用Plotly内置的世界地图（ISO-3国家代码适配）
    fig = px.choropleth(
        df,
        locations=country_code_col,  # 必须是ISO Alpha-3国家代码（如CHN、USA）
        locationmode="ISO-3",
        color=value_col,
        title=title,
        labels={value_col: "自杀率（每10万人）| Suicide Rate (per 100k)"},
        color_continuous_scale=px.colors.diverging.RdYlBu_r,  # 红（高）-黄（中）-蓝（低）
        hover_data={
            "Country Name": "国家 | Country",
            country_code_col: "国家代码 | Country Code",
            value_col: ":,.2f"
        },
        template="plotly_white"
    )
    
    # 美化配置
    fig.update_geos(
        fitbounds="locations",  # 自动适配数据中的国家范围
        visible=False,  # 隐藏地图边框
        showcountries=True,  # 显示国家边界
        countrycolor="gray"  # 国家边界颜色
    )
    
    fig.update_layout(
        coloraxis_colorbar_title="自杀率（每10万人）| Suicide Rate (per 100k)",
        legend_title="国家 | Country"
    )
    
    st.plotly_chart(fig, use_container_width=True)

# -------------------------
# 深度分析图表函数
# -------------------------
def decade_comparison_chart(df: pd.DataFrame, decade_col: str, value_col: str, country_col: str, title: str) -> None:
    """
    年代对比图 | Decade Comparison Chart
    按年代聚合，支持单国家/全球平均对比
    """
    # 新增年代列（如1980-1989 → 1980s）
    df["Decade"] = (df[decade_col] // 10) * 10
    df["Decade Label"] = df["Decade"].astype(str) + "s"
    
    # 国家选择器（默认全球平均）
    countries = ["全球平均 | Global Average"] + sorted(df[country_col].unique())
    selected_country = st.selectbox("选择国家（默认全球平均）| Select Country (Global Average by Default)", countries)
    
    # 计算数据
    if selected_country == "全球平均 | Global Average":
        df_decade = df.groupby("Decade Label")[value_col].mean().reset_index()
    else:
        df_decade = df[df[country_col] == selected_country].groupby("Decade Label")[value_col].mean().reset_index()
    
    # 绘制柱状图
    fig = px.bar(
        df_decade,
        x="Decade Label",
        y=value_col,
        title=title,
        labels={
            "Decade Label": "年代 | Decade",
            value_col: "自杀率（每10万人）| Suicide Rate (per 100k)"
        },
        color=value_col,
        color_continuous_scale=px.colors.sequential.Blues,
        template="plotly_white"
    )
    
    # 美化配置
    fig.update_layout(
        xaxis_title="年代 | Decade",
        yaxis_title="自杀率（每10万人）| Suicide Rate (per 100k)",
        coloraxis_colorbar_title="自杀率 | Suicide Rate",
        hovermode="x"
    )
    
    st.plotly_chart(fig, use_container_width=True)

def top_bottom_country_chart(df: pd.DataFrame, country_col: str, value_col: str, top_n: int, title: str) -> None:
    """
    高低自杀率国家对比图 | Top/Bottom Countries Comparison Chart
    同时展示最高和最低的N个国家
    """
    # 按国家计算平均自杀率
    df_country_avg = df.groupby(country_col)[value_col].mean().reset_index()
    
    # 筛选Top N和Bottom N
    top_countries = df_country_avg.nlargest(top_n, value_col).assign(Type="最高 | Highest")
    bottom_countries = df_country_avg.nsmallest(top_n, value_col).assign(Type="最低 | Lowest")
    
    # 合并数据
    df_combined = pd.concat([top_countries, bottom_countries], ignore_index=True)
    
    # 绘制分组柱状图
    fig = px.bar(
        df_combined,
        x=country_col,
        y=value_col,
        color="Type",
        barmode="group",
        title=title,
        labels={
            country_col: "国家 | Country",
            value_col: "平均自杀率（每10万人）| Average Suicide Rate (per 100k)",
            "Type": "类型 | Type"
        },
        color_discrete_map={"最高 | Highest": "#e74c3c", "最低 | Lowest": "#2ecc71"},
        template="plotly_white"
    )
    
    # 美化配置
    fig.update_layout(
        xaxis_title="国家 | Country",
        yaxis_title="平均自杀率（每10万人）| Average Suicide Rate (per 100k)",
        xaxis_tickangle=-45,
        hovermode="x unified"
    )
    
    st.plotly_chart(fig, use_container_width=True)

def regional_comparison_chart(df: pd.DataFrame, country_col: str, region_mapping: dict, year_col: str, value_col: str, title: str) -> None:
    """
    地区聚合对比图 | Regional Aggregation Comparison Chart
    按自定义地区映射聚合，展示地区趋势
    """
    # 添加地区列
    df["Region"] = df[country_col].map(region_mapping)
    df_region = df.dropna(subset=["Region"])  # 过滤未匹配到地区的国家
    
    # 按地区和年份聚合
    df_regional_trend = df_region.groupby(["Region", year_col])[value_col].mean().reset_index()
    
    # 绘制线图
    fig = px.line(
        df_regional_trend,
        x=year_col,
        y=value_col,
        color="Region",
        title=title,
        labels={
            year_col: "年份 | Year",
            value_col: "平均自杀率（每10万人）| Average Suicide Rate (per 100k)",
            "Region": "地区 | Region"
        },
        hover_data={
            year_col: ":d",
            value_col: ":,.2f",
            "Region": True
        },
        template="plotly_white"
    )
    
    # 美化配置
    fig.update_layout(
        xaxis_title="年份 | Year",
        yaxis_title="平均自杀率（每10万人）| Average Suicide Rate (per 100k)",
        legend_title="地区 | Region",
        hovermode="x unified"
    )
    
    st.plotly_chart(fig, use_container_width=True)

def year_on_year_change_chart(df: pd.DataFrame, year_col: str, country_col: str, value_col: str, target_year: int, title: str) -> None:
    """
    同比变化率分析图 | Year-on-Year Change Chart
    计算目标年份相对于上一年的变化率
    """
    # 筛选目标年份和上一年数据
    prev_year = target_year - 1
    df_target = df[df[year_col] == target_year][[country_col, value_col]].rename(columns={value_col: f"value_{target_year}"})
    df_prev = df[df[year_col] == prev_year][[country_col, value_col]].rename(columns={value_col: f"value_{prev_year}"})
    
    # 处理无数据情况
    if df_target.empty or df_prev.empty:
        st.warning(f"{target_year}年或{prev_year}年无数据 | No data for {target_year} or {prev_year}")
        return
    
    # 合并数据并计算同比变化率
    df_yoy = pd.merge(df_target, df_prev, on=country_col, how="inner")
    df_yoy["YoY Change Rate (%)"] = (df_yoy[f"value_{target_year}"] - df_yoy[f"value_{prev_year}"]) / df_yoy[f"value_{prev_year}"] * 100
    
    # 处理变化率无穷大（上一年值为0）的情况
    df_yoy = df_yoy.replace([float('inf'), -float('inf')], pd.NA).dropna(subset=["YoY Change Rate (%)"])
    
    # 筛选变化率最大的15个国家（包含正负）
    if len(df_yoy) >= 15:
        df_yoy_sorted = df_yoy.sort_values("YoY Change Rate (%)", key=abs, ascending=False).head(15)
    else:
        df_yoy_sorted = df_yoy.sort_values("YoY Change Rate (%)", key=abs, ascending=False)
    
    # 绘制柱状图（使用兼容所有版本的红-绿发散色阶）
    fig = px.bar(
        df_yoy_sorted,
        x=country_col,
        y="YoY Change Rate (%)",
        color="YoY Change Rate (%)",
        # 替换为兼容版本：Plotly 所有版本都支持的 RdYlGn_r（红-黄-绿反转，负=红，正=绿）
        color_continuous_scale=px.colors.diverging.RdYlGn_r,
        title=title,
        labels={
            country_col: "国家 | Country",
            "YoY Change Rate (%)": "同比变化率 | YoY Change Rate (%)"
        },
        template="plotly_white"
    )
    
    # 添加0基准线
    fig.add_hline(y=0, line_dash="dash", line_color="gray", annotation_text="0% 基准线 | 0% Baseline")
    
    # 美化配置
    fig.update_layout(
        xaxis_title="国家 | Country",
        yaxis_title="同比变化率 | YoY Change Rate (%)",
        coloraxis_colorbar_title="变化率 | Change Rate (%)",
        xaxis_tickangle=-45,
        hovermode="x"
    )
    
    st.plotly_chart(fig, use_container_width=True)

# -------------------------
# 结论页面辅助图表函数（若需在结论页单独调用）
# -------------------------
def conclusion_trend_chart() -> None:
    """结论页：全球自杀率长期趋势图 | Conclusion Page: Global Long-term Trend Chart"""
    trend_data = pd.DataFrame({
        "Decade": ["1980s", "1990s", "2000s", "2010s", "2020s"],
        "Global Avg Suicide Rate": [12.3, 14.7, 13.9, 11.2, 9.8]
    })
    
    fig = px.line(
        trend_data,
        x="Decade",
        y="Global Avg Suicide Rate",
        title="全球平均自杀率（1980s-2020s）| Global Average Suicide Rate (1980s-2020s)",
        labels={
            "Decade": "年代 | Decade",
            "Global Avg Suicide Rate": "平均自杀率（每10万人）| Avg Suicide Rate (per 100k)"
        },
        color_discrete_sequence=["#e74c3c"],
        line_width=3,
        markers=True,
        marker_size=8,
        template="plotly_white"
    )
    
    fig.update_layout(
        xaxis_title="年代 | Decade",
        yaxis_title="平均自杀率（每10万人）| Avg Suicide Rate (per 100k)",
        hovermode="x"
    )
    
    st.plotly_chart(fig, use_container_width=True)

def conclusion_region_chart() -> None:
    """结论页：地区自杀率对比图 | Conclusion Page: Regional Comparison Chart"""
    region_data = pd.DataFrame({
        "Region": ["Europe", "Asia", "Americas", "Oceania", "Africa"],
        "Average Suicide Rate": [15.2, 11.8, 9.7, 8.9, 6.3],
        "Region_CN": ["欧洲 | Europe", "亚洲 | Asia", "美洲 | Americas", "大洋洲 | Oceania", "非洲 | Africa"]
    })
    
    fig = px.bar(
        region_data,
        x="Region_CN",
        y="Average Suicide Rate",
        title="各地区平均自杀率（1980-2023）| Average Suicide Rate by Region (1980-2023)",
        labels={
            "Region_CN": "地区 | Region",
            "Average Suicide Rate": "平均自杀率（每10万人）| Avg Suicide Rate (per 100k)"
        },
        color="Average Suicide Rate",
        color_continuous_scale=px.colors.sequential.Reds,
        template="plotly_white"
    )
    
    fig.update_layout(
        xaxis_title="地区 | Region",
        yaxis_title="平均自杀率（每10万人）| Avg Suicide Rate (per 100k)",
        coloraxis_colorbar_title="自杀率 | Suicide Rate"
    )
    
    st.plotly_chart(fig, use_container_width=True)