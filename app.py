# # 1️⃣ Imports
# import streamlit as st
# import plotly.express as px
# from utils.data_generator import generate_data
# from utils.preprocessing import merge_and_engineer
# from utils.risk_model import detect_anomalies, calculate_risk_score, classify_risk
# from utils.forecast import forecast_cases

# # 2️⃣ Page config + title
# st.set_page_config(page_title="Outbreak Dashboard", layout="wide")
# st.title("🚨 Disease Outbreak Early Warning System")

# st.set_page_config(page_title="Outbreak Dashboard", layout="wide")

# # 🔥 Custom CSS
# st.markdown("""
# <style>

# body {
#     background-color: #0B0F19;
# }

# .main {
#     background-color: #0B0F19;
# }

# section[data-testid="stSidebar"] {
#     background-color: #111827;
# }

# h1, h2, h3 {
#     color: white;
# }

# div.stMetric {
#     background-color: #1F2937;
#     padding: 20px;
#     border-radius: 16px;
#     box-shadow: 0px 4px 12px rgba(0,0,0,0.4);
# }

# .block-container {
#     padding-top: 2rem;
#     padding-bottom: 2rem;
# }

# </style>
# """, unsafe_allow_html=True)

# # 3️⃣ Data pipeline
# hospital_df, water_df = generate_data()
# df = merge_and_engineer(hospital_df, water_df)
# df = detect_anomalies(df)
# df = calculate_risk_score(df)
# df = classify_risk(df)

# # 4️⃣ Sidebar filter
# districts = df["district"].unique()
# selected_district = st.sidebar.selectbox("Select District", districts)

# filtered_df = df[df["district"] == selected_district]
# latest = filtered_df.iloc[-1]

# # 5️⃣ Metrics
# col1, col2, col3 = st.columns(3)
# with col1:
#     st.metric("Latest Cases", int(latest["cases"]))
# with col2:
#     st.metric("Risk Score", round(latest["risk_score"], 2))
# with col3:
#     st.metric("Risk Level", latest["risk_level"])

#     # Risk Alert Box
# if latest["risk_level"] == "Critical":
#     st.error("🚨 CRITICAL ALERT: Immediate intervention required!")
# elif latest["risk_level"] == "High":
#     st.warning("⚠ High Risk: Monitor situation closely.")
# elif latest["risk_level"] == "Moderate":
#     st.info("🟡 Moderate Risk: Stay Alert.")
# else:
#     st.success("✅ Low Risk: Situation Stable.")

#     # Forecast
# st.subheader("🔮 48-Hour Forecast")

# forecast = forecast_cases(filtered_df)

# fig_forecast = px.line(
#     forecast,
#     x="ds",
#     y="yhat",
#     title="Predicted Cases (Next 48 Hours)"
# )

# fig_forecast.add_scatter(
#     x=forecast["ds"],
#     y=forecast["yhat_upper"],
#     mode='lines',
#     name='Upper Bound',
#     line=dict(dash='dash')
# )

# fig_forecast.add_scatter(
#     x=forecast["ds"],
#     y=forecast["yhat_lower"],
#     mode='lines',
#     name='Lower Bound',
#     line=dict(dash='dash')
# )

# st.plotly_chart(fig_forecast, use_container_width=True)

# # Forecast Spike Alert
# latest_actual = filtered_df["cases"].iloc[-1]
# future_prediction = forecast["yhat"].iloc[-1]

# if future_prediction > latest_actual * 1.2:
#     st.error("🚨 Forecast Alert: Predicted 20% rise in next 48 hours!")

#     st.subheader("🧠 AI Decision Factors")

# st.write(f"""
# - Case Growth Contribution: {round(latest['normalized_growth'],2)}
# - Water Contamination Impact: {round(latest['water_risk'],2)}
# - Rolling Trend Influence: {round(latest['normalized_cases'],2)}
# - Anomaly Flag: {'Yes' if latest['is_anomaly'] == 1 else 'No'}
# """)

# st.subheader("🇮🇳 National Overview")

# latest_all = df.sort_values("date").groupby("district").tail(1)

# total_cases = latest_all["cases"].sum()
# avg_risk = latest_all["risk_score"].mean()
# critical_zones = (latest_all["risk_level"] == "Critical").sum()

# col1, col2, col3 = st.columns(3)

# with col1:
#     st.metric("Total Active Cases", int(total_cases))

# with col2:
#     st.metric("Average National Risk", round(avg_risk, 2))

# with col3:
#     st.metric("Critical Zones", int(critical_zones))

# district_coords = {
#     "District A": (28.61, 77.23),
#     "District B": (19.07, 72.87),
#     "District C": (13.08, 80.27),
#     "District D": (22.57, 88.36)
# }

# latest_risk = df.sort_values("date").groupby("district").tail(1)

# latest_risk["lat"] = latest_risk["district"].apply(lambda x: district_coords[x][0])
# latest_risk["lon"] = latest_risk["district"].apply(lambda x: district_coords[x][1])

# st.subheader("🗺 Outbreak Risk Heatmap")

# fig_map = px.scatter_mapbox(
#     latest_risk,
#     lat="lat",
#     lon="lon",
#     size="risk_score",
#     color="risk_score",
#     hover_name="district",
#     hover_data=["risk_level"],
#     color_continuous_scale="Reds",
#     size_max=40,
#     zoom=4,
#     height=500
# )

# fig_map.update_layout(mapbox_style="carto-darkmatter")
# fig_map.update_layout(margin={"r":0,"t":0,"l":0,"b":0})

# st.plotly_chart(fig_map, use_container_width=True)




import streamlit as st
import plotly.express as px
from utils.data_generator import generate_data
from utils.preprocessing import merge_and_engineer
from utils.risk_model import detect_anomalies, calculate_risk_score, classify_risk
from utils.forecast import forecast_cases

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(page_title="Outbreak Dashboard", layout="wide")

# -------------------------------------------------
# CUSTOM DARK THEME
# -------------------------------------------------
st.markdown("""
<style>
body { background-color: #0B0F19; }
.main { background-color: #0B0F19; }
section[data-testid="stSidebar"] { background-color: #111827; }
h1, h2, h3, h4 { color: white; }

div.stMetric {
    background-color: #1F2937;
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.4);
}

.block-container { padding-top: 2rem; padding-bottom: 2rem; }
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# TITLE + SYSTEM STATUS
# -------------------------------------------------
st.markdown("""
<h1 style='text-align: center; color: white; font-size: 48px; margin-bottom: 10px;'>
DISEASE OUTBREAK EARLY WARNING SYSTEM
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
background-color:#111827;
padding:12px;
border-radius:12px;
text-align:center;
color:#FACC15;
font-weight:bold;">
System Status: Monitoring Active | AI Engine Running
</div>
""", unsafe_allow_html=True)

st.divider()

# -------------------------------------------------
# DATA PIPELINE
# -------------------------------------------------
hospital_df, water_df = generate_data()
df = merge_and_engineer(hospital_df, water_df)
df = detect_anomalies(df)
df = calculate_risk_score(df)
df = classify_risk(df)

# -------------------------------------------------
# NATIONAL OVERVIEW
# -------------------------------------------------
st.subheader("National Overview")

latest_all = df.sort_values("date").groupby("district").tail(1)

total_cases = latest_all["cases"].sum()
avg_risk = latest_all["risk_score"].mean()
critical_zones = (latest_all["risk_level"] == "Critical").sum()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div style="background-color:#1F2937;padding:25px;border-radius:20px;text-align:center;">
        <h4 style="color:#9CA3AF;">Total Active Cases</h4>
        <h1 style="color:#60A5FA;">{int(total_cases)}</h1>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div style="background-color:#1F2937;padding:25px;border-radius:20px;text-align:center;">
        <h4 style="color:#9CA3AF;">Average Risk Score</h4>
        <h1 style="color:#FACC15;">{round(avg_risk,2)}</h1>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div style="background-color:#1F2937;padding:25px;border-radius:20px;text-align:center;">
        <h4 style="color:#9CA3AF;">Critical Zones</h4>
        <h1 style="color:#EF4444;">{critical_zones}</h1>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# -------------------------------------------------
# SIDEBAR CONTROL
# -------------------------------------------------
st.sidebar.markdown("## Control Panel")
districts = df["district"].unique()
selected_district = st.sidebar.selectbox("Select District", districts)

filtered_df = df[df["district"] == selected_district]
latest = filtered_df.iloc[-1]

# -------------------------------------------------
# DISTRICT OVERVIEW
# -------------------------------------------------
st.subheader(f"{selected_district} Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Latest Cases", int(latest["cases"]))

with col2:
    st.metric("Risk Score", round(latest["risk_score"], 2))

with col3:
    st.metric("Risk Level", latest["risk_level"])

# Risk Alert
if latest["risk_level"] == "Critical":
    st.error("🚨 CRITICAL ALERT: Immediate intervention required!")
elif latest["risk_level"] == "High":
    st.warning("⚠ High Risk: Monitor situation closely.")
elif latest["risk_level"] == "Moderate":
    st.info("🟡 Moderate Risk: Stay Alert.")
else:
    st.success("Low Risk: Situation Stable.")

st.divider()

# -------------------------------------------------
# TREND CHART
# -------------------------------------------------
fig = px.line(filtered_df, x="date", y="cases", title="Cases Trend Over Time")
fig.update_layout(paper_bgcolor="#0B0F19", plot_bgcolor="#0B0F19", font=dict(color="white"))
st.plotly_chart(fig, use_container_width=True)

st.divider()

# -------------------------------------------------
# FORECAST SECTION
# -------------------------------------------------
st.subheader("48-Hour Forecast")

forecast = forecast_cases(filtered_df)

fig_forecast = px.line(forecast, x="ds", y="yhat", title="Predicted Cases")
fig_forecast.add_scatter(x=forecast["ds"], y=forecast["yhat_upper"], mode='lines', name='Upper Bound')
fig_forecast.add_scatter(x=forecast["ds"], y=forecast["yhat_lower"], mode='lines', name='Lower Bound')
fig_forecast.update_layout(paper_bgcolor="#0B0F19", plot_bgcolor="#0B0F19", font=dict(color="white"))

st.plotly_chart(fig_forecast, use_container_width=True)

latest_actual = filtered_df["cases"].iloc[-1]
future_prediction = forecast["yhat"].iloc[-1]

if future_prediction > latest_actual * 1.2:
    st.error("Forecast Alert: Predicted 20% rise in next 48 hours!")

st.divider()

# -------------------------------------------------
# HEATMAP
# -------------------------------------------------
st.subheader("Outbreak Risk Heatmap")

district_coords = {
    "District A": (28.61, 77.23),
    "District B": (19.07, 72.87),
    "District C": (13.08, 80.27),
    "District D": (22.57, 88.36)
}

latest_risk = df.sort_values("date").groupby("district").tail(1)
latest_risk["lat"] = latest_risk["district"].apply(lambda x: district_coords[x][0])
latest_risk["lon"] = latest_risk["district"].apply(lambda x: district_coords[x][1])

fig_map = px.scatter_mapbox(
    latest_risk,
    lat="lat",
    lon="lon",
    size="risk_score",
    color="risk_score",
    hover_name="district",
    hover_data=["risk_level"],
    color_continuous_scale="Reds",
    size_max=40,
    zoom=4,
    height=500
)

fig_map.update_layout(mapbox_style="carto-darkmatter",
                      paper_bgcolor="#0B0F19",
                      plot_bgcolor="#0B0F19",
                      margin={"r":0,"t":0,"l":0,"b":0})

st.plotly_chart(fig_map, use_container_width=True)

st.divider()

# -------------------------------------------------
# AI EXPLANATION
# -------------------------------------------------
st.subheader("AI Decision Factors")

st.write(f"""
- Case Growth Contribution: {round(latest['normalized_growth'],2)}
- Water Contamination Impact: {round(latest['water_risk'],2)}
- Rolling Trend Influence: {round(latest['normalized_cases'],2)}
- Anomaly Flag: {'Yes' if latest['is_anomaly'] == 1 else 'No'}
""")

st.divider()

# -------------------------------------------------
# EXPORT REPORT
# -------------------------------------------------
st.subheader("Export Report")

csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    label="Download District Report (CSV)",
    data=csv,
    file_name=f"{selected_district}_report.csv",
    mime="text/csv",
)

if latest["risk_level"] == "Critical":
    st.markdown("""
    <div style="background-color:#3A0000;padding:15px;border-radius:10px;color:white;font-weight:bold;">
        SMS Alert Sent to Health Authorities!
    </div>
    """, unsafe_allow_html=True)