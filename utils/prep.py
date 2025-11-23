# utils/prep.py
import pandas as pd
import numpy as np

def preprocess_data(df_raw):
    """
    全球自杀率数据预处理（适配4列字段：Country Name, Country Code, Year, Suicide Rate）
    Global suicide rate data preprocessing (adapts to 4 columns)
    """
    df = df_raw.copy()
    
    # 初始化清理日志（记录处理细节）
    cleaning_log = {
        "duplicates_removed": 0,
        "outliers_corrected": 0,
        "invalid_records_removed": 0
    }
    
    # 1. 字符串清洗：去除国家名称和代码的多余空格、特殊字符
    str_cols = ["Country Name", "Country Code"]
    for col in str_cols:
        df[col] = df[col].astype(str).str.strip()  # 去除前后空格
        df[col] = df[col].str.replace(r'["\']', '', regex=True)  # 去除引号
        df[col] = df[col].str.replace(r'\s+', ' ', regex=True)  # 合并多个空格为单个

    # 2. 移除重复记录（按国家+年份组合去重）
    initial_rows = len(df)
    df = df.drop_duplicates(subset=["Country Name", "Year"], keep="first")
    cleaning_log["duplicates_removed"] = initial_rows - len(df)

    # 3. 数据类型转换
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce").astype("Int64")  # 可空整数型
    df["Suicide Rate"] = pd.to_numeric(df["Suicide Rate"], errors="coerce")  # 浮点型

    # 4. 数值合理性校验与异常值处理
    # 自杀率：非负 + 不超过100/10万人（超过则设为NaN）
    outliers = (df["Suicide Rate"] < 0) | (df["Suicide Rate"] > 100)
    cleaning_log["outliers_corrected"] = outliers.sum()
    df.loc[outliers, "Suicide Rate"] = np.nan

    # 年份：保留1980-2023年的数据（可根据实际数据集调整范围）
    invalid_years = ~df["Year"].between(1980, 2023)
    cleaning_log["invalid_records_removed"] += invalid_years.sum()
    df = df[~invalid_years]

    # 5. 保存清理日志到DataFrame属性
    df.cleaning_log = cleaning_log

    return df