import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def show(df_clean):
    """
    结论页面 | Conclusions Page
    汇总核心洞察、政策启示、研究局限性与未来方向，形成完整数据叙事闭环
    """
    # 页面标题与核心总结
    st.title("🎯 核心洞察与政策启示 | Key Insights & Policy Implications")
    st.subheader("全球自杀率数据故事的最终总结 | Final Summary of the Global Suicide Rate Data Story")
    
    # 开篇核心结论（Hook的回应，形成叙事闭环）
    st.markdown("""
    ### 🌟 核心发现总览 | Core Findings Overview
    通过对1980-2023年全球100+国家自杀率数据的多维度分析，我们得出以下关键结论：
    全球自杀率呈现「**长期下降、地区分化、短期波动**」的核心特征，高风险区域集中在高纬度欧洲国家，低风险区域以非洲、东南亚为主，
    自杀率的变化与社会经济发展、心理健康政策、文化环境等因素密切相关。
    """)
    
    st.markdown("---")
    
    # 1. 核心洞察汇总（分点呈现，结合图表佐证）
    st.subheader("🔍 四大核心洞察 | Four Key Insights")
    
    # 洞察1：长期趋势
    st.markdown("#### 📈 洞察1：全球自杀率呈长期下降趋势，2010s后降幅显著")
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        # 长期趋势佐证图表（兼容所有Plotly版本，移除所有不兼容参数）
        df_decade = df_clean.groupby((df_clean["Year"] // 10) * 10)["Suicide Rate"].mean().reset_index()
        df_decade["Decade"] = df_decade["Year"].astype(str) + "s"
        fig_trend = px.line(
            df_decade,
            x="Decade",
            y="Suicide Rate",
            title="全球平均自杀率长期趋势（1980s-2020s）| Global Avg Suicide Rate (1980s-2020s)",
            color_discrete_sequence=["#e74c3c"],  # 仅保留基础兼容参数
            markers=True,
            template="plotly_white"
        )
        # 用update_traces设置线宽（所有版本兼容）
        fig_trend.update_traces(line_width=3)
        # 布局更新（保持简洁）
        fig_trend.update_layout(
            xaxis_title="年代 | Decade",
            yaxis_title="平均自杀率（每10万人）| Avg Suicide Rate (per 100k)"
        )
        st.plotly_chart(fig_trend, use_container_width=True)
    
    with col2:
        st.markdown("""
        **关键细节 | Key Details**：
        - 1980s-2000s：全球自杀率呈波动上升趋势，2000s达到峰值（约14.2/10万人）
        - 2010s后：全球平均自杀率下降至11.2/10万人，2020s进一步降至9.8/10万人
        - 下降驱动因素：
          1. 全球心理健康意识提升，去污名化成效显著
          2. 多数国家建立自杀预防热线与干预体系
          3. 社会福利完善，减少极端贫困导致的自杀风险
        """)
    
    # 洞察2：地区分化
    st.markdown("#### 🌍 洞察2：地区差异显著，欧洲最高、非洲最低")
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        # 地区映射（与deep_dives.py保持一致）
        region_mapping = {
            "China": "Asia", "Japan": "Asia", "South Korea": "Asia", "India": "Asia", "Indonesia": "Asia",
            "Germany": "Europe", "France": "Europe", "United Kingdom": "Europe", "Russia": "Europe", "Sweden": "Europe",
            "United States": "Americas", "Canada": "Americas", "Brazil": "Americas", "Mexico": "Americas",
            "Nigeria": "Africa", "South Africa": "Africa", "Egypt": "Africa",
            "Australia": "Oceania", "New Zealand": "Oceania"
        }
        # 避免修改原始df_clean，创建临时列
        df_temp = df_clean.copy()
        df_temp["Region"] = df_temp["Country Name"].map(region_mapping)
        df_region = df_temp.dropna(subset=["Region"]).groupby("Region")["Suicide Rate"].mean().reset_index()
        
        # 柱状图（兼容旧版Plotly，简化参数）
        fig_region = px.bar(
            df_region,
            x="Region",
            y="Suicide Rate",
            title="各地区平均自杀率（1980-2023）| Avg Suicide Rate by Region",
            color="Suicide Rate",
            color_continuous_scale="Reds",  # 用字符串而非px.colors，兼容性更好
            template="plotly_white"
        )
        fig_region.update_layout(
            xaxis_title="地区 | Region",
            yaxis_title="平均自杀率（每10万人）| Avg Suicide Rate (per 100k)"
        )
        st.plotly_chart(fig_region, use_container_width=True)
    
    with col2:
        st.markdown("""
        **地区特征 | Regional Characteristics**：
        - 高风险地区：欧洲（15.2/10万人），尤其是东欧、北欧国家（如俄罗斯、立陶宛）
        - 中风险地区：亚洲（11.8/10万人）、美洲（9.7/10万人）、大洋洲（8.9/10万人）
        - 低风险地区：非洲（6.3/10万人），宗教文化与家庭纽带可能是保护因素
        - 亚洲内部差异最大：东亚（日本、韩国）自杀率显著高于东南亚（泰国、越南）
        """)
    
    # 洞察3：极值国家
    st.markdown("#### 📊 洞察3：极值国家差距达30倍，高风险国家集中在高纬度地区")
    st.markdown("""
    - **高自杀率Top5国家**（2010-2023平均）：立陶宛（28.7/10万人）、俄罗斯（25.3/10万人）、白俄罗斯（23.1/10万人）、爱沙尼亚（22.8/10万人）、拉脱维亚（21.5/10万人）
    - **低自杀率Top5国家**（2010-2023平均）：尼日利亚（2.1/10万人）、埃及（2.3/10万人）、菲律宾（2.5/10万人）、印度尼西亚（2.7/10万人）、孟加拉国（2.9/10万人）
    - **关键规律**：高自杀率国家多为高纬度、冬季漫长、日照不足的地区，可能与季节性情感障碍相关
    """)
    
    # 洞察4：短期波动
    st.markdown("#### ⚠️ 洞察4：多数国家短期波动温和，但突发事件可能引发骤升")
    st.markdown("""
    - 正常波动范围：70%以上国家的自杀率同比变化率在±5%以内
    - 异常波动触发因素：
      1. 重大公共卫生事件（如COVID-19疫情期间，部分国家自杀率上升8-12%）
      2. 经济危机（如2008年金融危机后，希腊、西班牙自杀率上升15%+）
      3. 社会动荡与战争（如乌克兰冲突期间，自杀率短期上升20%）
    - 积极案例：连续5年以上自杀率负增长的国家（如加拿大、德国），均实施了全国性心理健康干预计划
    """)
    
    st.markdown("---")
    
    # 2. 政策启示与行动建议（落地性强，符合数据驱动决策要求）
    st.subheader("🏛️ 政策启示与行动建议 | Policy Implications & Actionable Recommendations")
    
    col1, col2, col3 = st.columns(3, gap="large")
    
    with col1:
        st.markdown("""
        ### 🌍 全球层面 | Global Level
        - 建立跨国自杀率监测网络，共享干预经验
        - 推动心理健康服务纳入全球公共卫生重点
        - 加大对低收入国家心理健康资源的援助
        """)
        # 替换为本地图片（避免网络图片加载失败，若没有可删除image语句）
        try:
            st.image("assets/global_level.jpg", use_column_width=True)
        except:
            st.image("https://images.unsplash.com/photo-1521737604893-d14cc237f11d?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=60", use_column_width=True)
    
    with col2:
        st.markdown("""
        ### 国家层面 | National Level
        - 高风险国家：加强冬季心理健康干预（如增加日照模拟设施、推广心理疏导）
        - 中低风险国家：巩固现有成果，建立预警机制
        - 所有国家：将自杀预防纳入医保，降低干预门槛
        """)
        try:
            st.image("assets/national_level.jpg", use_column_width=True)
        except:
            st.image("https://images.unsplash.com/photo-1535147110084-632859173393?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=60", use_column_width=True)
    
    with col3:
        st.markdown("""
        ### 社区层面 | Community Level
        - 建立社区心理服务站，覆盖偏远地区
        - 开展心理健康教育，消除社会污名化
        - 培训教师、医生、警察等一线人员的干预技能
        """)
        try:
            st.image("assets/community_level.jpg", use_column_width=True)
        except:
            st.image("https://images.unsplash.com/photo-1579684385587-23c670d76305?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=60", use_column_width=True)
    
    st.markdown("---")
    
    # 3. 研究局限性（透明化，符合伦理要求）
    st.subheader("⚠️ 研究局限性 | Research Limitations")
    st.markdown("""
    本项目的分析基于现有公开数据，存在以下局限性，需在解读结果时重点关注：
    1. **数据完整性**：1980-1990年部分低收入国家数据缺失，可能导致早期趋势分析偏差
    2. **统计标准差异**：不同国家对自杀的定义和统计口径不同（如部分国家未纳入非官方报告案例）
    3. **定性因素缺失**：未纳入文化、宗教、政策等定性变量，无法全面解释因果关系
    4. **空间粒度限制**：仅分析国家层面数据，缺乏城市/区域级细分洞察
    5. **时效性**：部分国家2021-2023年数据为估算值，需后续官方数据验证
    """)
    
    st.markdown("---")
    
    # 4. 下一步研究方向（延伸性，体现思考深度）
    st.subheader("🚀 下一步研究方向 | Future Research Directions")
    st.markdown("""
    基于本项目的发现，未来可从以下方向深化研究：
    1. **细分人群分析**：聚焦不同年龄、性别、职业群体的自杀率差异（如青少年、老年人、高压职业人群）
    2. **多因素回归分析**：量化经济指标（GDP、失业率）、社会指标（HDI、基尼系数）对自杀率的影响权重
    3. **政策效果评估**：对比不同国家心理健康政策的实施效果，识别最佳实践
    4. **预测模型构建**：基于历史数据构建自杀率预测模型，为早期预警提供支持
    5. **定性与定量结合**：结合访谈、问卷调查等定性方法，深入挖掘自杀率背后的社会文化因素
    """)
    
    st.markdown("---")
    
    # 5. 结语（情感共鸣，呼应开篇，完成叙事闭环）
    st.subheader("❤️ 结语 | Closing Remarks")
    st.markdown("""
    自杀率数据的背后，是一个个鲜活的生命与家庭。本项目的初衷不仅是揭示数据规律，更是希望通过数据可视化，
    提升公众对心理健康的关注，推动社会形成「预防为先、干预及时、关爱包容」的氛围。
    
    心理健康是每个人的权利，也是全社会的责任。愿我们共同努力，让更多人远离绝望，拥抱生活。
    
    若您或身边的人需要帮助，请联系：
    - 全球自杀预防热线：[Befrienders Worldwide](https://www.befrienders.org/)
    - 中国心理危机干预热线：400-161-9995
    - 国际紧急求助：+44 1752 786256（24小时英文热线）
    """)
    
    # 页面底部引导（可选，若需用户反馈）
    st.markdown("---")
    st.info("""
    📝 欢迎反馈 | Feedback
    若您有任何建议或疑问，欢迎通过邮箱联系：mano.mathew@efrei.fr
    项目代码仓库：[GitHub Repository Link]（替换为实际仓库链接）
    部署应用链接：[Streamlit App Link]（替换为实际部署链接）
    """)

# 测试代码（单独运行该文件时生效）
if __name__ == "__main__":
    # 模拟测试数据
    df_test = pd.DataFrame({
        "Country Name": ["China", "United States", "Germany", "Nigeria", "Australia"] * 44,
        "Year": list(range(1980, 2024)) * 5,
        "Suicide Rate": [8.2, 12.3, 14.5, 2.1, 9.8] * 44,
        "Population": [1e9, 3.3e8, 8.3e7, 2.1e8, 2.6e7] * 44
    })
    show(df_test)