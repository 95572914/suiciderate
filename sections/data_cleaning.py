import streamlit as st
import pandas as pd
import numpy as np
from utils.prep import preprocess_data

def show(df_raw):
    """
    全球自杀率数据集介绍与清理（中英双语版）
    Global Suicide Rate Dataset Introduction & Cleaning (Bilingual Version)
    """
    # 页面标题（中英双语对称）
    st.title("🌍 全球自杀率数据集 | Global Suicide Rate Dataset")

    # 数据来源与文件信息（双语标注）
    st.caption("数据来源: 世界卫生组织(WHO) 自杀统计数据库 | Source: WHO Suicide Statistics Database")
    st.caption("数据集文件: data/global_suicide_rates.csv | Dataset File: data/global_suicide_rates.csv")
    st.caption("字段说明: Country Name(国家名) | Country Code(国家代码) | Year(年份) | Suicide Rate(自杀率/10万人)")
    st.caption("Column Explanation: Country Name | Country Code | Year | Suicide Rate (per 100,000 population)")

    st.markdown("---")  # 分隔线

    # -------------------------
    # 数据集概览（双语展示核心信息）
    # -------------------------
    st.subheader("📊 数据集概览 | Dataset Overview")
    
    # 核心指标卡片（2列布局，双语标签）
    col1, col2 = st.columns(2)
    with col1:
        st.metric("总记录数 | Total Rows", f"{df_raw.shape[0]:,}")
        st.metric("覆盖国家/地区数 | Number of Countries/Regions", df_raw['Country Name'].nunique())
    with col2:
        st.metric("字段数量 | Number of Columns", df_raw.shape[1])
        st.metric("时间跨度 | Time Span", f"{df_raw['Year'].min()} - {df_raw['Year'].max()}")
    
    # 字段详情表格（双语完整对应）
    st.markdown("### 字段详情 | Column Details")
    field_details = pd.DataFrame({
        "字段名 | Column Name": ["Country Name", "Country Code", "Year", "Suicide Rate"],
        "数据类型 | Data Type": [str(df_raw[col].dtype) for col in df_raw.columns],
        "中文说明 | Chinese Description": [
            "国家/地区名称（如中国、美国）",
            "ISO国家代码（如CN、US，便于地图可视化）",
            "统计年份（整数型）",
            "自杀率（每10万人中的自杀人数，核心指标）"
        ],
        "英文说明 | English Description": [
            "Name of country/region (e.g., China, United States)",
            "ISO country code (e.g., CN, US, for map visualization)",
            "Statistical year (integer type)",
            "Suicide rate (number of suicides per 100,000 population, core indicator)"
        ]
    })
    st.dataframe(field_details, use_container_width=True)

    st.markdown("---")

    # -------------------------
    # 数据清理步骤（双语完整对应）
    # -------------------------
    st.subheader("🧹 数据清理步骤 | Data Cleaning Steps")
    st.info("""
    ### 中文清理说明 | Chinese Cleaning Explanation
    针对自杀率核心数据集的专项清理操作：
    1. **字符串清洗**: 去除国家名称、国家代码中的多余空格和特殊字符（如引号、空格）
    2. **重复值处理**: 移除 (国家+年份) 组合重复的记录（避免同一国家同一年份多次统计）
    3. **数值合理性校验**: 
       - 自杀率非负校验（排除负数异常值）
       - 自杀率上限校验（合理范围：0-100/10万人，超过则标记为缺失值）
    4. **数据类型转换**: 确保年份为整数型、自杀率为浮点型
    5. **缺失值标记**: 保留关键字段缺失值（后续分析中可选择过滤或填充）

    ### English Cleaning Explanation
    Specialized cleaning operations for the core suicide rate dataset:
    1. **String Cleaning**: Remove extra spaces and special characters (e.g., quotes, spaces) from country names and codes
    2. **Duplicate Removal**: Delete duplicate records by (Country + Year) combination (avoid multiple counts for the same country in the same year)
    3. **Numerical Rationality Check**:
       - Non-negative validation for suicide rate (exclude negative outliers)
       - Upper limit check for suicide rate (valid range: 0-100 per 100k population, mark as missing if exceeded)
    4. **Data Type Conversion**: Ensure Year is integer type and Suicide Rate is float type
    5. **Missing Value Marking**: Retain missing values in key fields (can be filtered or filled in subsequent analysis)
    """)

    # 清理前缺失值统计（双语表头）
    st.markdown("### 清理前缺失值统计 | Missing Values Before Cleaning")
    missing_stats = df_raw.isnull().sum()
    missing_df = pd.DataFrame({
        "字段 | Column": missing_stats.index,
        "缺失数量 | Missing Count": missing_stats.values,
        "缺失比例 | Missing Ratio": (missing_stats.values / len(df_raw) * 100).round(2).astype(str) + "%"
    })
    st.dataframe(missing_df, use_container_width=True)

    st.markdown("---")

    # -------------------------
    # 执行数据预处理（双语加载提示）
    # -------------------------
    st.subheader("⚙️ 执行数据清理 | Executing Data Cleaning")
    with st.spinner("正在清理数据... | Cleaning data..."):
        df_clean = preprocess_data(df_raw)  # 这里定义df_clean，局部变量
    
    # 清理结果反馈（双语提示+双语指标）
    st.success("✅ 数据清理完成 | Data cleaned successfully!")
    if hasattr(df_clean, 'cleaning_log'):
        log = df_clean.cleaning_log
        col1, col2, col3 = st.columns(3)
        col1.metric("移除重复记录数 | Duplicates Removed", log["duplicates_removed"])
        col2.metric("修正异常值数 | Outliers Corrected", log["outliers_corrected"])
        col3.metric("保留有效记录数 | Valid Rows Retained", f"{len(df_clean):,}")

    st.markdown("---")

    # -------------------------
    # 清理后数据统计（双语表头+双语说明）
    # -------------------------
    st.subheader("📈 清理后数据统计 | Post-Cleaning Summary")

    # 数值列统计（双语表头+自定义格式化，修正col未定义问题）
    st.markdown("### 数值字段统计 | Numerical Columns Summary")
    num_cols = ["Year", "Suicide Rate"]
    # 确保df_clean存在且包含所需列
    if not df_clean.empty and all(col in df_clean.columns for col in num_cols):
        num_summary = df_clean[num_cols].describe().T
        # 重命名统计指标为双语
        num_summary.index.name = "字段 | Column"
        num_summary.columns = [
            "计数 | Count", "均值 | Mean", "标准差 | Std", 
            "最小值 | Min", "25%分位数 | 25%", "50%分位数 | 50%", 
            "75%分位数 | 75%", "最大值 | Max"
        ]
        # 自定义格式化函数（根据字段名判断格式）
        def format_value(value, field_name):
            if field_name == "Year":
                return "{:.0f}".format(value)
            else:  # Suicide Rate
                return "{:.3f}".format(value)
        
        # 应用格式化
        formatted_summary = num_summary.copy()
        for col in formatted_summary.columns:
            formatted_summary[col] = formatted_summary.apply(
                lambda row: format_value(row[col], row.name), axis=1
            )
        st.dataframe(formatted_summary, use_container_width=True)
    else:
        st.warning("⚠️ 数值字段不存在或数据为空 | Numerical columns do not exist or data is empty")

    # 分类列统计（双语表头+双语说明）
    st.markdown("### 分类字段统计 | Categorical Columns Summary")
    cat_cols = ["Country Name", "Country Code"]
    if not df_clean.empty and all(col in df_clean.columns for col in cat_cols):
        cat_summary = df_clean[cat_cols].describe(include='all').T[['count', 'unique', 'top', 'freq']]
        cat_summary.index.name = "字段 | Column"
        cat_summary.columns = ["记录数 | Count", "唯一值数 | Unique", "最频繁值 | Top", "出现频次 | Freq"]
        st.dataframe(cat_summary, use_container_width=True)
        st.caption("注：最频繁值表示该国家/代码在数据集中覆盖的年份最多 | Note: Top = country/code with the most years of data coverage")
    else:
        st.warning("⚠️ 分类字段不存在或数据为空 | Categorical columns do not exist or data is empty")

    st.markdown("---")

    # -------------------------
    # 数据质量验证（双语完整对应）
    # -------------------------
    st.subheader("✅ 数据质量验证 | Data Quality Validation")
    if not df_clean.empty:
        validation_results = [
            [
                "Country Name", 
                "国家名称非空 | Non-null country name", 
                "通过 | Pass" if df_clean["Country Name"].notna().all() else "失败 | Fail"
            ],
            [
                "Country Code", 
                "国家代码非空 | Non-null country code", 
                "通过 | Pass" if df_clean["Country Code"].notna().all() else "失败 | Fail"
            ],
            [
                "Year", 
                "年份在合理范围(1980-2023) | Year in valid range (1980-2023)", 
                "通过 | Pass" if df_clean["Year"].between(1980, 2023).all() else "失败 | Fail"
            ],
            [
                "Suicide Rate", 
                "自杀率在合理范围(0-100/10万) | Suicide rate in valid range (0-100/100k)", 
                "通过 | Pass" if df_clean["Suicide Rate"].between(0, 100).all() else "失败 | Fail"
            ],
            [
                "Country+Year", 
                "无重复国家-年份组合 | No duplicate country-year pairs", 
                "通过 | Pass" if df_clean[["Country Name", "Year"]].duplicated().sum() == 0 else "失败 | Fail"
            ]
        ]

        st.dataframe(
            pd.DataFrame(validation_results, columns=["字段 | Field", "验证项 | Validation Item", "结果 | Result"]),
            use_container_width=True
        )
    else:
        st.warning("⚠️ 无数据可进行质量验证 | No data available for quality validation")

    st.markdown("---")

    # -------------------------
    # 数据预览（双语标题+双语说明）
    # -------------------------
    st.subheader("👀 清理后数据预览 | Clean Data Preview")
    if not df_clean.empty:
        st.dataframe(df_clean.head(10), use_container_width=True)
        st.caption(f"显示前10行数据 | Showing first 10 rows (总计: {len(df_clean):,} 行 | total: {len(df_clean):,} rows)")
    else:
        st.warning("⚠️ 无清理后数据可预览 | No clean data available for preview")

    st.markdown("---")

    # 页面底部引导（双语提示）
    st.success("""
    🚀 数据清理完成！可前往【趋势分析】或【国家对比】页面进行深度分析 | 
    Data cleaning completed! Proceed to the Trend Analysis or Country Comparison pages for in-depth analysis.
    """)

    return df_clean