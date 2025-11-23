import streamlit as st
from utils.io import load_data
from sections import intro, data_cleaning, overview, deep_dives, conclusion
from utils.prep import preprocess_data
st.set_page_config(page_title="Suicide Rate Dashboard", layout="wide")

@st.cache_data
def get_raw_data():
    """Load raw dataset """
    df = load_data()
    return df

def get_clean_data():
    df_raw = load_data()
    df_clean = preprocess_data(df_raw)
    return df_clean

df_raw = get_raw_data()
df_clean = get_clean_data()

# 构建tables数据
@st.cache_data(show_spinner="Loading tables...")
def get_tables(df_clean):
    """构建总览页面所需的结构化数据 | Build structured data for overview page"""
    # KPI计算
    kpi = {
        "avg_suicide_rate": df_clean["Suicide Rate"].mean(),
        "max_suicide_rate": df_clean["Suicide Rate"].max(),
        "total_countries": df_clean["Country Name"].nunique(),
        "min_year": df_clean["Year"].min(),
        "max_year": df_clean["Year"].max()
    }
    
    return {
        "kpi": kpi,
        "timeseries": df_clean.groupby(["Year", "Country Name"])["Suicide Rate"].mean().reset_index()
    }

tables = get_tables(df_clean)  # 定义tables变量

st.sidebar.image("assets/EFREI-logo.png", use_container_width=True)
st.sidebar.image("assets/WUT-Logo.png", use_container_width=True)

# Sidebar contact info
st.sidebar.markdown(
    """
    **作者Author**  
    Guanlin Xiao  
    📧 guanlin.xiao@efrei.net  
    """
)

st.sidebar.markdown(
    """
    **Supervisor**  
    Pro.Mano Mathew 
    📧 mano.mathew@efrei.fr
    """
)

# Sidebar navigation / 侧边栏导航
st.sidebar.title("Navigation ")
page = st.sidebar.radio(
    "Select page ",
    ["Intro", "Data Cleaning", "Overview", "Deep Dives", "conclusions"]  # 新增 Country Cluster
)

# Page display / 页面显示
if page.startswith("Intro"):
    intro.show()
elif page.startswith("Data Cleaning"):
    df_clean = data_cleaning.show(df_raw)
elif page.startswith("Overview"):
    overview.show(df_clean, tables)  # 现在tables已定义
elif page.startswith("Deep Dives"):
    if 'df_clean' not in locals():
        st.warning("Please clean the data first")
    else:
        deep_dives.show(df_clean)
elif page.startswith("conclusions"):
    conclusion.show(df_clean)