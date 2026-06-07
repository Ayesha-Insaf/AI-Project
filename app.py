import os
import requests
import streamlit as st
import numpy as np
import pandas as pd
import pickle
import plotly.express as px
import folium
from streamlit_folium import st_folium
import datetime

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="AI Rainfall Dashboard",
    page_icon="🌧",
    layout="wide"
)

# ================= CSS =================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');

    html, body {
        font-family: 'Inter', sans-serif !important;
        background-color: #001f3f !important;
        margin: 0 !important;
        padding: 0 !important;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif !important;
        background-color: #001f3f !important;
    }

    #root, .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMainBlockContainer"],
    [data-testid="block-container"],
    .block-container, .main, .main > div {
        background-color: #001f3f !important;
        color: #ffffff !important;
    }

    [data-testid="stHeader"] {
        background-color: #001f3f !important;
        border-bottom: 1px solid #1f3b6b !important;
    }

    [data-testid="stToolbar"] { background-color: #001f3f !important; }
    .stDeployButton { background-color: #001f3f !important; }

    header[data-testid="stHeader"] {
        background: #001f3f !important;
        backdrop-filter: none !important;
    }

    [data-testid="stAppViewContainer"]::before,
    [data-testid="stAppViewContainer"]::after {
        background-color: #001f3f !important;
    }

    .stApp {
        background-color: #001f3f !important;
        color: #ffffff !important;
    }

    /* ================= TABS ================= */
    [data-testid="stTabs"] { background-color: transparent !important; }

    button[data-baseweb="tab"] {
        color: #93c5fd !important;
        font-weight: 600 !important;
        font-size: 15px !important;
        background-color: transparent !important;
    }

    button[data-baseweb="tab"] p,
    button[data-baseweb="tab"] span,
    button[data-baseweb="tab"] div {
        color: #93c5fd !important;
        font-weight: 600 !important;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        color: #ffffff !important;
        border-bottom: 3px solid #3b82f6 !important;
    }

    button[data-baseweb="tab"][aria-selected="true"] p,
    button[data-baseweb="tab"][aria-selected="true"] span,
    button[data-baseweb="tab"][aria-selected="true"] div {
        color: #ffffff !important;
    }

    button[data-baseweb="tab"]:hover {
        color: #ffffff !important;
        background-color: rgba(59, 130, 246, 0.15) !important;
    }

    button[data-baseweb="tab"]:hover p,
    button[data-baseweb="tab"]:hover span {
        color: #ffffff !important;
    }

    [data-testid="stTabs"] [role="tablist"] {
        border-bottom: 1px solid #1f3b6b !important;
    }

    /* ================= SELECTBOX LABEL ================= */
    .stSelectbox label,
    .stSelectbox > label,
    [data-testid="stSelectbox"] label,
    div[data-testid="stSelectbox"] > label {
        color: #ffffff !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        opacity: 1 !important;
    }

    /* ================= RADIO BUTTON ================= */
    .stRadio label,
    .stRadio > label,
    [data-testid="stRadio"] label,
    div[data-testid="stRadio"] > label {
        color: #ffffff !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        opacity: 1 !important;
    }

    .stRadio div[role="radiogroup"] label,
    .stRadio div[role="radiogroup"] p,
    .stRadio div[role="radiogroup"] span {
        color: #ffffff !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        opacity: 1 !important;
    }

    /* ================= ALL LABELS GLOBALLY ================= */
    label, .stMarkdown label,
    [data-testid="stWidgetLabel"],
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] span {
        color: #ffffff !important;
        opacity: 1 !important;
        font-weight: 600 !important;
    }

    /* ================= MULTISELECT ================= */
    .stMultiSelect label,
    [data-testid="stMultiSelect"] label {
        color: #ffffff !important;
        font-weight: 600 !important;
        opacity: 1 !important;
    }

    /* ================= ST.INFO TEXT FIX ================= */
    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span,
    [data-testid="stAlert"] div,
    [data-testid="stAlert"] strong,
    div[role="alert"] p,
    div[role="alert"] span,
    div[role="alert"] strong {
        color: #ffffff !important;
        opacity: 1 !important;
    }

    /* ================= SIDEBAR ================= */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #071022, #001629) !important;
    }

    [data-testid="stSidebar"] * { color: #ffffff !important; }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #ffffff !important;
        font-size: 22px !important;
        font-weight: 700 !important;
        letter-spacing: 0.5px !important;
        margin-bottom: 4px !important;
        text-shadow: 0 0 20px rgba(96, 165, 250, 0.4) !important;
    }

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] .stSelectbox label {
        color: #93c5fd !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        letter-spacing: 1.5px !important;
        text-transform: uppercase !important;
        margin-bottom: 6px !important;
    }

    [data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] > div {
        background: linear-gradient(135deg, #0d2d52, #0b2444) !important;
        color: #ffffff !important;
        border-radius: 12px !important;
        border: 1px solid rgba(59, 130, 246, 0.5) !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.05) !important;
        padding: 4px 8px !important;
    }

    [data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] > div:hover {
        border-color: rgba(96, 165, 250, 0.8) !important;
        box-shadow: 0 4px 20px rgba(59, 130, 246, 0.2) !important;
    }

    [data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] span {
        color: #ffffff !important;
        font-weight: 600 !important;
        font-size: 15px !important;
    }

    div[data-baseweb="select"] svg,
    div[data-baseweb="select"] path {
        fill: #60a5fa !important;
        opacity: 1 !important;
        visibility: visible !important;
    }

    div[role="listbox"] {
        background-color: #0b2a4d !important;
        color: #ffffff !important;
        border: 1px solid #1d4ed8 !important;
        border-radius: 12px !important;
    }

    div[role="option"] {
        background-color: #0b2a4d !important;
        color: #ffffff !important;
    }

    div[role="option"]:hover {
        background-color: #1d4ed8 !important;
        color: #ffffff !important;
    }

    div[aria-selected="true"] {
        background-color: #2563eb !important;
        color: #ffffff !important;
    }

    [data-testid="stSidebar"] .element-container { margin-bottom: 4px !important; }

    [data-testid="stSidebar"] .stMarkdown p {
        color: #e2e8f0 !important;
        font-size: 14px !important;
        line-height: 1.8 !important;
        margin: 0 !important;
    }

    [data-testid="stSidebar"] .stMarkdown strong {
        color: #60a5fa !important;
        font-weight: 700 !important;
    }

    /* ================= WEATHER CARD ================= */
    .weather-card {
        background: linear-gradient(145deg, #1e3f6e 0%, #0e2a50 40%, #071d3d 100%) !important;
        border: 1px solid rgba(96, 165, 250, 0.35) !important;
        border-radius: 18px !important;
        padding: 20px 18px !important;
        margin-top: 12px !important;
        position: relative !important;
        overflow: hidden !important;
        box-shadow: 0 10px 40px rgba(0,0,0,0.5) !important;
    }

    .weather-card::before {
        content: '' !important;
        position: absolute !important;
        top: -40px !important;
        right: -40px !important;
        width: 120px !important;
        height: 120px !important;
        background: radial-gradient(circle, rgba(59,130,246,0.15) 0%, transparent 70%) !important;
        pointer-events: none !important;
    }

    .weather-card-title {
        font-size: 13px !important;
        font-weight: 700 !important;
        letter-spacing: 1.8px !important;
        text-transform: uppercase !important;
        color: #93c5fd !important;
        margin-bottom: 16px !important;
    }

    .weather-stat-row {
        display: flex !important;
        justify-content: space-between !important;
        align-items: center !important;
        padding: 10px 0 !important;
        border-bottom: 1px solid rgba(255,255,255,0.06) !important;
    }

    .weather-stat-row:last-child {
        border-bottom: none !important;
        padding-bottom: 0 !important;
    }

    .weather-stat-label {
        font-size: 12px !important;
        color: #93c5fd !important;
        font-weight: 500 !important;
    }

    .weather-stat-value {
        font-size: 14px !important;
        color: #ffffff !important;
        font-weight: 700 !important;
    }

    [data-testid="stSidebar"] pre,
    [data-testid="stSidebar"] .stCodeBlock {
        background-color: #071022 !important;
        border: 1px solid #1d4ed8 !important;
        color: #ffffff !important;
    }

    /* ================= CARDS ================= */
    .stMetric, .stTable, .stDataFrame, .stPlotlyChart {
        background-color: #0b2a4d !important;
        padding: 20px !important;
        border-radius: 14px !important;
        border: 1px solid #1f3b6b !important;
        box-shadow: 0 6px 18px rgba(0,0,0,0.25) !important;
        color: #ffffff !important;
    }

    /* ================= DATAFRAME ================= */
    [data-testid="stDataFrame"] {
        background-color: #0b2a4d !important;
        border-radius: 12px !important;
        border: 1px solid #1f3b6b !important;
    }

    [data-testid="stDataFrame"] th,
    [data-testid="stDataFrame"] td,
    [data-testid="stDataFrame"] span,
    [data-testid="stDataFrame"] div,
    [data-testid="stDataFrame"] p {
        color: #ffffff !important;
        font-weight: 500 !important;
    }

    [data-testid="stDataFrame"] th {
        background-color: #0f3460 !important;
        color: #60a5fa !important;
        font-weight: 700 !important;
        font-size: 13px !important;
    }

    [data-testid="stDataFrame"] td:first-child {
        color: #93c5fd !important;
        font-weight: 600 !important;
    }

    [data-testid="stDataFrame"] td {
        color: #e2e8f0 !important;
        background-color: #0b2a4d !important;
    }

    [data-testid="stDataFrame"] tr:nth-child(even) td {
        background-color: #0d3158 !important;
    }

    [data-testid="stDataFrame"] tr:hover td {
        background-color: #1a4a7a !important;
    }

    .stTable table { color: #ffffff !important; border-collapse: collapse !important; }

    .stTable th {
        background-color: #0f3460 !important;
        color: #60a5fa !important;
        font-weight: 700 !important;
        padding: 10px 14px !important;
        border-bottom: 2px solid #1d4ed8 !important;
    }

    .stTable td {
        color: #e2e8f0 !important;
        padding: 8px 14px !important;
        border-bottom: 1px solid #1f3b6b !important;
    }

    /* ================= BUTTONS ================= */
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #2563eb, #1d4ed8);
        color: #ffffff !important;
        border: none;
        padding: 10px 24px;
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.2s ease;
        width: 100%;
    }

    div.stButton > button:first-child:hover {
        background: linear-gradient(135deg, #1d4ed8, #1e40af);
        box-shadow: 0 6px 18px rgba(37, 99, 235, 0.35);
    }

    /* ================= SELECTBOX ================= */
    div[data-baseweb="select"] > div {
        color: #ffffff !important;
        font-weight: 600 !important;
        background-color: #0b2a4d !important;
        border: 1px solid #1d4ed8 !important;
        border-radius: 10px !important;
    }

    div[data-baseweb="select"] svg {
        fill: #ffffff !important;
        color: #ffffff !important;
        opacity: 1 !important;
        visibility: visible !important;
        stroke: #ffffff !important;
    }

    div[data-baseweb="select"] > div > div:last-child svg,
    div[data-baseweb="select"] > div > div:last-child path,
    div[data-baseweb="select"] path {
        fill: #ffffff !important;
        stroke: #ffffff !important;
        opacity: 1 !important;
    }

    [data-baseweb="list-item"] {
        color: #ffffff !important;
        background-color: #0b2a4d !important;
        font-weight: 500 !important;
    }

    [data-baseweb="list-item"]:hover {
        background-color: #1d4ed8 !important;
        color: #ffffff !important;
    }

    [data-baseweb="list-item"][aria-selected="true"] {
        background-color: #2563eb !important;
        color: #ffffff !important;
    }

    /* ================= HEADERS ================= */
    h1, h2, h3 { color: #60a5fa !important; font-weight: 700 !important; }

    [data-testid="stMetricValue"] { color: #3b82f6 !important; font-weight: 700 !important; }
    [data-testid="stMetricLabel"] { color: #ffffff !important; }

    /* ================= LEAFLET COMPLETELY HIDDEN ================= */
    .leaflet-control,
    .leaflet-control-container,
    .leaflet-control-attribution,
    .leaflet-control-scale,
    .leaflet-bottom,
    .leaflet-top {
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
    }

</style>
""", unsafe_allow_html=True)

# ================= CHART LAYOUT HELPER =================
def chart_layout(fig, title=""):
    fig.update_layout(
        title=dict(text=title, font=dict(color="#ffffff", size=16)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(11,42,77,0.5)",
        font=dict(color="#ffffff", family="Inter"),
        xaxis=dict(
            color="#ffffff",
            tickfont=dict(color="#ffffff"),
            title_font=dict(color="#ffffff"),
            gridcolor="rgba(255,255,255,0.08)",
            linecolor="rgba(255,255,255,0.15)",
        ),
        yaxis=dict(
            color="#ffffff",
            tickfont=dict(color="#ffffff"),
            title_font=dict(color="#ffffff"),
            gridcolor="rgba(255,255,255,0.08)",
            linecolor="rgba(255,255,255,0.15)",
        ),
        legend=dict(
            font=dict(color="#ffffff"),
            bgcolor="rgba(0,0,0,0)"
        ),
        coloraxis_colorbar=dict(
            tickfont=dict(color="#ffffff"),
            title_font=dict(color="#ffffff")
        ),
        margin=dict(t=50, b=40, l=40, r=20)
    )
    return fig

# ================= LOAD DATA =================
@st.cache_data
def load_data():
    df = pd.read_csv("GlobalWeatherRepository.csv")
    return df

df = load_data()

city_centers = {
    "Islamabad": [33.6938, 73.0662],
    "Paris": [48.8566, 2.3522],
    "London": [51.5050, -0.118092],
    "Dublin": [53.349805, -6.26031],
    "Hanoi": [21.0285, 105.8521],
    "Amsterdam": [52.3676, 4.9041],
    "Sofia": [42.6977, 23.3219],
    "Kuala Lumpur": [3.1492, 101.6937],
    "New Delhi": [28.6300, 77.2085],
    "Brussels": [50.8430, 4.3517],
    "Tokyo": [35.6895, 139.6917],
    "Berlin": [52.5188, 13.3817],
    "New York": [40.7128, -74.0060],
    "Sydney": [-33.8688, 151.2093],
    "Rome": [41.9028, 12.4964],
    "Amman": [31.950900, 35.940200],
    "Cairo": [30.0495, 31.2400],
    "Riga": [56.9460, 24.1060],
    "Istanbul": [41.0082, 28.9784],
    "Conakry": [9.5150, -13.6970]
}

city_countries = {
    "Islamabad": "Pakistan", "Paris": "France", "London": "United Kingdom",
    "Dublin": "Ireland", "Hanoi": "Vietnam", "Amsterdam": "Netherlands",
    "Sofia": "Bulgaria", "Kuala Lumpur": "Malaysia", "New Delhi": "India",
    "Brussels": "Belgium", "Tokyo": "Japan", "Berlin": "Germany",
    "New York": "United States of America", "Sydney": "Australia",
    "Rome": "Italy", "Amman": "Jordan", "Cairo": "Egypt",
    "Riga": "Latvia", "Istanbul": "Turkey", "Conakry": "Guinea",
}

location_rows = []
for city, coords in city_centers.items():
    location_rows.append({
        "location_name": city,
        "country": city_countries.get(city, ""),
        "latitude": coords[0],
        "longitude": coords[1],
        "count": 0,
    })

location_options = pd.DataFrame(location_rows)
location_options = location_options.sort_values("location_name").reset_index(drop=True)
locations = location_options["location_name"].tolist()

# ================= WEATHER API =================
API_KEY = os.environ.get("WEATHERAPI_KEY", "09aad6242ff246ada82182030261105")

def get_live_weather(location):
    if not API_KEY:
        return {"temp": 0, "humidity": 0, "cloud": 0,
                "pressure": 0, "wind": 0, "precip": 0,
                "lat": None, "lon": None}
    try:
        url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={location}"
        response = requests.get(url)
        data = response.json()
        if "error" in data:
            raise ValueError(data["error"].get("message", "Weather API error"))
        return {
            "temp":     data["current"]["temp_c"],
            "humidity": data["current"]["humidity"],
            "cloud":    data["current"]["cloud"],
            "pressure": data["current"]["pressure_mb"],
            "wind":     data["current"]["wind_mph"],
            "precip":   data["current"]["precip_mm"],
            "lat":      data["location"]["lat"],
            "lon":      data["location"]["lon"]
        }
    except Exception as e:
        st.error(f"Weather API Error: {e}")
        return {"temp": 0, "humidity": 0, "cloud": 0,
                "pressure": 0, "wind": 0, "precip": 0,
                "lat": None, "lon": None}

# ================= LOAD MODEL =================
@st.cache_resource
def load_model():
    return pickle.load(open("model.pkl", "rb"))

model = load_model()

# ================= RAINFALL CLASSIFICATION =================
def classify_rainfall(rain):
    if rain < 0.05:
        return "No Rain", "🟢 Safe", "No risk of flooding"
    elif rain < 0.10:
        return "Light Rain", "🟡 Low Risk", "Minor wet conditions"
    elif rain < 0.20:
        return "Moderate Rain", "🟠 Medium Risk", "Possible water logging"
    else:
        return "Heavy Rain", "🔴 High Risk", "Flood possibility"

def get_risk_color(risk):
    return {
        "🟢 Safe":        "#22c55e",
        "🟡 Low Risk":    "#eab308",
        "🟠 Medium Risk": "#f97316",
        "🔴 High Risk":   "#ef4444"
    }.get(risk, "#3b82f6")

# ================= HEADER =================
st.title("🌧 AI Rainfall Intensity & Risk Prediction System")
st.write(
    "This dashboard predicts rainfall risk using live weather data and a trained Random Forest model. "
    "Select a city to see current weather, predicted rainfall, and risk level."
)

# ================= SIDEBAR =================
st.sidebar.header("🌤 Weather Input")

location_name = st.sidebar.selectbox(
    "Select Location",
    locations,
    index=0,
    key="location_select"
)

city_stats = location_options[
    location_options["location_name"] == location_name
].iloc[0]

if st.sidebar.button("🔄 Refresh Weather"):
    st.rerun()

# ================= LIVE WEATHER =================
weather = get_live_weather(f"{location_name}, {city_stats['country']}")

temp     = weather["temp"]
humidity = weather["humidity"]
cloud    = weather["cloud"]
pressure = weather["pressure"]
wind     = weather["wind"]
precip   = weather["precip"]

lat = weather.get("lat")
lon = weather.get("lon")
if lat is None or lon is None:
    lat = float(city_stats["latitude"])
    lon = float(city_stats["longitude"])
else:
    lat = float(lat)
    lon = float(lon)

# ================= WEATHER CARD =================
now = datetime.datetime.now().strftime("%H:%M:%S")

st.sidebar.markdown(f"""
<div class="weather-card">
    <div class="weather-card-title">⚡ Live Weather Stats</div>
    <div class="weather-stat-row">
        <span class="weather-stat-label">🌡 Temperature</span>
        <span class="weather-stat-value">{temp}°C</span>
    </div>
    <div class="weather-stat-row">
        <span class="weather-stat-label">💧 Humidity</span>
        <span class="weather-stat-value">{humidity}%</span>
    </div>
    <div class="weather-stat-row">
        <span class="weather-stat-label">☁ Cloud Cover</span>
        <span class="weather-stat-value">{cloud}%</span>
    </div>
    <div class="weather-stat-row">
        <span class="weather-stat-label">🔵 Pressure</span>
        <span class="weather-stat-value">{pressure} mb</span>
    </div>
    <div class="weather-stat-row">
        <span class="weather-stat-label">💨 Wind Speed</span>
        <span class="weather-stat-value">{wind} mph</span>
    </div>
    <div class="weather-stat-row">
        <span class="weather-stat-label">🌧 Precipitation</span>
        <span class="weather-stat-value">{precip} mm</span>
    </div>
    <div style="margin-top:14px; padding-top:10px;
                border-top:1px solid rgba(255,255,255,0.08);
                font-size:11px; color:#64748b; text-align:right;">
        ⏱ Updated: {now}
    </div>
</div>
""", unsafe_allow_html=True)

# ================= PREDICTION =================
input_data = np.array([[temp, humidity, cloud, pressure, wind]])
pred = model.predict(input_data)[0]
level, risk, msg = classify_rainfall(pred)
risk_color = get_risk_color(risk)

# ================= MAIN SECTION =================
st.header(f"🧠 Intelligence Analysis: {location_name}")

col1, col2, col3 = st.columns(3)
col1.metric("Predicted Rainfall", f"{pred:.3f} inches")
col2.metric("Intensity Level", level)
col3.metric("Risk Status", risk)

st.markdown(f"""
<div style="
    background: linear-gradient(135deg, {risk_color}22, {risk_color}11);
    border: 2px solid {risk_color};
    border-radius: 14px;
    padding: 18px 24px;
    margin: 16px 0;
    display: flex;
    align-items: center;
    justify-content: space-between;
">
    <div>
        <div style="font-size:22px; font-weight:700; color:{risk_color};">{risk}</div>
        <div style="font-size:14px; color:#cbd5e1; margin-top:4px;">
            🌧 AI Assessment: {msg}
        </div>
    </div>
    <div style="font-size:48px; opacity:0.6;">
        {'🌊' if risk == '🔴 High Risk' else '🌦' if risk == '🟠 Medium Risk' else '🌤' if risk == '🟡 Low Risk' else '☀️'}
    </div>
</div>
""", unsafe_allow_html=True)

st.success(f"🌧 AI Assessment: {msg}")

# ================= MAP =================
st.subheader(f"🗺 Precise Location: {location_name}")

marker_loc = city_centers.get(location_name, [lat, lon])

folium_map = folium.Map(
    location=marker_loc,
    zoom_start=13,
    tiles="Esri.WorldStreetMap",
    control_scale=False,
    attr=" "
)

folium.CircleMarker(
    location=marker_loc,
    radius=5,
    color="#d9534f",
    fill=True,
    fill_color="#d9534f",
    fill_opacity=0.85,
    popup=f"{location_name}, {city_stats['country']}",
    tooltip=location_name
).add_to(folium_map)

st_folium(folium_map, width=900, height=550)

# ================= EDA =================
st.divider()
st.header("📊 EDA Dashboard")

tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 Data Overview",
    "📈 Visual Trends",
    "🔥 Correlations",
    "🧠 AI Insights"
])

# ================= TAB 1 =================
with tab1:
    st.subheader("Dataset Summary")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())
    col4.metric("Duplicates", df.duplicated().sum())
    st.table(df.describe().T)

# ================= TAB 2 =================
with tab2:
    feature = st.selectbox(
        "EDA Feature",
        ["temperature_celsius", "humidity", "cloud", "pressure_mb", "wind_mph"]
    )

    chart_type = st.radio("Chart Type", ["Histogram", "Box Plot"], horizontal=True)

    if chart_type == "Histogram":
        fig = px.histogram(
            df, x=feature,
            title=f"Distribution of {feature}",
            color_discrete_sequence=["#3b82f6"],
            labels={feature: feature.replace("_", " ").title()}
        )
    else:
        fig = px.box(
            df, y=feature,
            title=f"Box Plot of {feature}",
            color_discrete_sequence=["#3b82f6"],
            labels={feature: feature.replace("_", " ").title()}
        )

    st.plotly_chart(chart_layout(fig), use_container_width=True)

    fig2 = px.scatter(
        df.sample(min(1500, len(df))),
        x="humidity", y="precip_mm",
        title="Humidity vs Rainfall",
        color_discrete_sequence=["#06b6d4"],
        labels={"humidity": "Humidity (%)", "precip_mm": "Rainfall (mm)"}
    )
    st.plotly_chart(chart_layout(fig2), use_container_width=True)

    st.subheader("🌧 Top 10 Rainiest Countries")
    top_countries = (
        df.groupby("country")["precip_mm"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )
    fig3 = px.bar(
        top_countries,
        x="country", y="precip_mm",
        title="Average Rainfall by Country (Top 10)",
        color="precip_mm",
        color_continuous_scale=["#3b82f6", "#06b6d4"],
        labels={"country": "Country", "precip_mm": "Avg Rainfall (mm)"}
    )
    fig3.update_layout(coloraxis_showscale=False)
    st.plotly_chart(chart_layout(fig3), use_container_width=True)

# ================= TAB 3 =================
with tab3:
    corr = df[["temperature_celsius", "humidity", "cloud",
               "pressure_mb", "wind_mph", "precip_mm"]].corr()
    fig_corr = px.imshow(
        corr, text_auto=True,
        color_continuous_scale="Blues",
        title="Feature Correlation Heatmap"
    )
    fig_corr.update_traces(textfont=dict(color="#ffffff"))
    st.plotly_chart(chart_layout(fig_corr), use_container_width=True)

    most_correlated = corr["precip_mm"].drop("precip_mm").abs().idxmax()
    corr_val = corr["precip_mm"][most_correlated]

    # FIXED: replaced st.info with styled markdown for white text
    st.markdown(f"""
    <div style="
        background: rgba(59, 130, 246, 0.15);
        border: 1px solid rgba(59, 130, 246, 0.4);
        border-radius: 10px;
        padding: 16px 20px;
        margin-top: 10px;
    ">
        <span style="font-size:18px;">💡</span>
        <span style="color:#ffffff; font-size:15px; font-weight:500; margin-left:8px;">
            <b style="color:#60a5fa;">Key Finding:</b>
            <b style="color:#ffffff;"> {most_correlated}</b>
            has the strongest correlation with rainfall
            (<b style="color:#ffffff;">{corr_val:.2f}</b>).
            When {most_correlated} is
            {'high' if corr_val > 0 else 'low'},
            rainfall tends to be higher.
        </span>
    </div>
    """, unsafe_allow_html=True)

# ================= TAB 4 =================
with tab4:
    st.subheader("🚨 Extreme Analysis")
    c1, c2, c3 = st.columns(3)
    c1.metric("Max Rainfall", f"{df['precip_mm'].max():.2f} mm")
    c2.metric("Max Temp", f"{df['temperature_celsius'].max():.1f} °C")
    c3.metric("Max Wind", f"{df['wind_mph'].max():.1f} mph")

    st.subheader("⚠ Top 5 Critical Rainfall Events")
    top_rain = df.nlargest(5, "precip_mm")[
        ["country", "location_name", "precip_mm"]
    ]
    st.dataframe(top_rain, use_container_width=True)