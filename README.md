
## 📊 Sales Dashboard (Streamlit + Plotly)

An interactive Sales Dashboard built using Streamlit, Plotly, and Pandas.
This project demonstrates data analysis, visualization, and dashboarding—perfect for Data Analyst & BI portfolios.

---

### 🚀 Features
- Interactive Filters:
- Filter by Region and Product
- Key Metrics (KPIs):
- Total Sales
- Average Order Value
- Total Transactions
- Visualizations:
- Bar Chart – Sales by Product
- Line Chart – Monthly Sales Trend
- Pie Chart – Regional Sales Distribution
- Responsive Streamlit App:
- Optimized for mobile & desktop
- Caching for faster performance

---

### 🛠 Tech Stack
- Python 3.9+
- Streamlit – Web dashboard framework
- Pandas – Data manipulation
- Plotly Express – Interactive visualizations
- Seaborn (optional) – Advanced plots

---

### 📂 Project Structure
```
sales-dashboard/
│
├── data/
│   └── sales_data.csv        # Sample generated sales data
├── app.py                    # Main Streamlit app
├── generate_data.py          # Script to generate sample CSV data
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

---

### Setup Instructions

#### Clone Repository
```
git clone https://github.com/alphatushar/sales-dashboard.git
cd sales-dashboard
```

#### Create Virtual Environment & Install Dependencies
```
python -m venv .venv
source .venv/bin/activate    # macOS/Linux
.venv\Scripts\activate       # Windows
pip install -r requirements.txt
```

#### Generate Sample Data
```
python generate_data.py
```

#### Run Streamlit Dashboard
```
streamlit run app.py
```

---

### 🎯 Learning Highlights
- Hands-on data filtering & aggregation with Pandas
- Creating interactive visualizations with Plotly
- Building real-world dashboards for Data Analyst portfolios
- Deploying Python apps to the cloud with Streamlit

---

### Examples
![screenshot](example/screenshot%201.png)
![screenshot](example/screenshot%202.png)
![screenshot](example/screenshot%203.png)

---

### Author
Tushar Sharma