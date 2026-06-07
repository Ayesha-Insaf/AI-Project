# 🌧 AI Rainfall Intensity & Risk Prediction System

An intelligent web-based dashboard that predicts rainfall intensity and flood risk levels using live weather data and a trained Random Forest machine learning model. The system monitors weather conditions across 20 major global cities and provides real-time predictions with a comprehensive EDA dashboard.

---

## 🎯 What This Project Does

- **Live Weather Data**: Fetches real-time temperature, humidity, cloud cover, pressure, wind speed, and precipitation from WeatherAPI
- **AI Prediction**: A trained Random Forest model predicts rainfall intensity in inches based on current weather conditions
- **Risk Classification**: Automatically classifies predicted rainfall into 4 risk levels:
  - 🟢 Safe — No Rain
  - 🟡 Low Risk — Light Rain
  - 🟠 Medium Risk — Moderate Rain
  - 🔴 High Risk — Heavy Rain / Flood Possibility
- **Colored Risk Badge**: Visual alert badge changes color based on predicted risk level
- **Interactive Map**: Shows the selected city on a Folium map with a location marker
- **EDA Dashboard** with 4 tabs:
  - 🔍 Data Overview — Dataset statistics and summary table
  - 📈 Visual Trends — Histograms, box plots, scatter plots, top 10 rainiest countries
  - 🔥 Correlations — Feature correlation heatmap with plain English insight
  - 🧠 AI Insights — Extreme weather events and top 5 critical rainfall events
- **Sidebar Weather Card**: Displays live stats with last-updated timestamp
- **Refresh Button**: Re-fetches live weather on demand
- **20 Global Cities**: Amman, Amsterdam, Berlin, Brussels, Cairo, Conakry, Dublin, Hanoi, Islamabad, Istanbul, Kuala Lumpur, London, New Delhi, New York, Paris, Riga, Rome, Sofia, Sydney, Tokyo

---

## 📁 Project Structure
├── app.py                          # Main Streamlit dashboard
├── model.py                        # Model training script
├── GlobalWeatherRepository.csv     # Historical weather dataset
├── model.pkl                       # Trained Random Forest model
├── requirements.txt                # Python dependencies
└── README.md                       # Project documentation

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip

### Installation

1. Clone or download this project

2. Install dependencies:
```bash
pip install -r requirements.txt
```


### Run the App
```bash
py -m streamlit run app.py
```

Opens at `http://localhost:8501`

---

## 🔧 How It Works

### Step 1 — Select a City
Choose any of the 20 predefined cities from the sidebar dropdown.

### Step 2 — Live Weather Fetch
The app calls WeatherAPI and retrieves current temperature, humidity, cloud cover, pressure, wind speed, and precipitation for that city.

### Step 3 — ML Prediction
The 5 weather values are passed into the trained Random Forest model which predicts rainfall intensity in inches.

### Step 4 — Risk Assessment
The predicted value is classified into a risk level and displayed as a colored badge with an AI assessment message.

### Step 5 — Explore the Data
The EDA dashboard lets you explore the full GlobalWeatherRepository dataset through charts, heatmaps, and statistics.

---

## 🤖 Machine Learning Model

| Detail | Value |
|--------|-------|
| Algorithm | Random Forest |
| Input Features | Temperature, Humidity, Cloud Cover, Pressure, Wind Speed |
| Output | Predicted Rainfall (inches) + Risk Level |
| Training Data | GlobalWeatherRepository.csv |

To retrain the model:
```bash
python model.py
```

---

## 📊 Dataset

**GlobalWeatherRepository.csv** — Historical global weather records containing:
`location_name`, `country`, `temperature_celsius`, `humidity`, `cloud`, `pressure_mb`, `wind_mph`, `precip_mm`

---

## 📚 Technologies Used

| Technology | Purpose |
|-----------|---------|
| Streamlit | Web dashboard |
| scikit-learn | Random Forest model |
| pandas, numpy | Data processing |
| Plotly | Interactive charts |
| Folium | Interactive map |
| WeatherAPI | Live weather data |
| Custom CSS | Dark blue themed UI |

---

## 🎓 Academic Context

Developed as a Final Project for **AI Subject — 6th Semester BSCS**, demonstrating:
- End-to-end ML model training and deployment
- Real-time API integration
- Data visualization and exploratory analysis
- Interactive dashboard development with Streamlit

---

## 👤 Author

**Ayesha Insaf**  
BSCS — 6th Semester