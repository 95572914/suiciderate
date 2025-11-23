# Sales Dashboard (Streamlit)

This project is an interactive **Sales Dashboard** built with **Streamlit**.  
It provides a complete workflow from **data cleaning** to **visual analytics**, 
including end-to-end sales data processing and actionable insight extraction—helping users efficiently grasp sales performance, regional characteristics, and market trends.


## 🚀 Features
- **Data Cleaning Page**: Upload, preview, and preprocess raw sales data.  
  Supports handling common data issues (duplicates, missing values, format inconsistencies) with one-click operations.
- **Overview Dashboard**:  
  - Core KPIs (total sales revenue, average product price, total quantity sold) with real-time updates  
  - Sales distribution by product line (comparable across categories)  
  - Sales performance by country (intuitive regional comparison)  
  - Time-series sales trends (supports daily/weekly/monthly granularity)  
- **Deep Dive Analysis**:  
  - Specific country insights (top-selling products, sales fluctuation reasons)  
  - Seasonal trend analysis (identify peak sales periods and off-seasons)  
  - Pricing exploration (analyze the relationship between price and sales volume)  
- **Country Clustering**:  
  - Group countries by similarity in sales patterns (based on metrics like sales scale, product preference)  
  - Visualize cluster characteristics with interactive charts  
  - Generate cluster-specific business insights  


## 📁 Project Structure
```
final_project/
├── app.py
├── README.md
├── requirements.txt
├── assets/
├── data/
├── sections/
│   ├── overview.py
│   ├── deep_dives.py
│   ├── clustering.py
│   └── cleaning.py
└── utils/
    ├── loaders.py
    ├── charts.py
    └── helpers.py
```


## ▶️ Run the App
```bash
streamlit run app.py
```


## 📦 Requirements
See `requirements.txt` in this project for detailed dependency lists.  
Core dependencies include:  
- streamlit (dashboard framework)  
- pandas (data processing)  
- plotly (interactive visualization)  
- scikit-learn (clustering analysis)  


## ✨ Author
Xiao Guanlin