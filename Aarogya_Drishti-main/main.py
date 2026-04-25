import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import IsolationForest
from prophet import Prophet
from haversine import haversine, Unit
import random

# --- 1. Load All Datasets and Train Models on Startup ---

print("Loading all data sources and training AI models...")

# Model 1: Symptom Prediction
df_symptoms = pd.read_csv("disease_data.csv")
X_symptoms = df_symptoms.drop('disease', axis=1)
y_symptoms = df_symptoms['disease']
symptom_model = DecisionTreeClassifier()
symptom_model.fit(X_symptoms.values, y_symptoms)
print("✅ 1/4: Symptom Prediction model trained.")

# Model 2: Outbreak Forecasting
df_forecast = pd.read_csv("historical_cases.csv")
df_forecast['ds'] = pd.to_datetime(df_forecast['ds'])
forecast_model = Prophet()
forecast_model.fit(df_forecast)
print("✅ 2/4: Outbreak Forecasting model trained.")

# Model 3: Anomaly Detection
df_anomaly = pd.read_csv("normal_symptoms.csv")
anomaly_model = IsolationForest(contamination='auto', random_state=42)
anomaly_model.fit(df_anomaly.values)
print("✅ 3/4: Anomaly Detection model trained.")

# Model 4: Geospatial Resource Database
df_hospitals = pd.read_csv("hospitals_gurgaon.csv")
print(f"✅ 4/4: Loaded {len(df_hospitals)} hospitals for Gurgaon.")


# --- 2. Set up the API ---
app = FastAPI()
all_symptoms_list = list(X_symptoms.columns)

# Define API Request Models
class SymptomRequest(BaseModel):
    symptoms: list[str]

class ResourceRequest(BaseModel):
    disease: str
    case_count: int
    lat: float
    lon: float

# --- 3. Create API Endpoints ---

@app.post("/predict-disease")
def predict_disease(request: SymptomRequest):
    """Predicts a disease based on a list of symptoms."""
    input_data = [0] * len(all_symptoms_list)
    for symptom in request.symptoms:
        if symptom.lower() in all_symptoms_list:
            index = all_symptoms_list.index(symptom.lower())
            input_data[index] = 1
    prediction = symptom_model.predict([input_data])
    return {"predicted_disease": prediction[0]}

@app.get("/forecast-outbreak")
def get_forecast():
    """Forecasts the number of new cases for the next 7 days."""
    future = forecast_model.make_future_dataframe(periods=7)
    forecast = forecast_model.predict(future)
    forecast_data = forecast[['ds', 'yhat']].tail(7)
    forecast_data['ds'] = forecast_data['ds'].dt.strftime('%Y-%m-%d')
    return {"forecast": forecast_data.to_dict('records')}

@app.post("/check-anomaly")
def check_for_anomaly(request: SymptomRequest):
    """Checks if a combination of symptoms is a rare anomaly."""
    input_data = [0] * len(all_symptoms_list)
    for symptom in request.symptoms:
        if symptom.lower() in all_symptoms_list:
            index = all_symptoms_list.index(symptom.lower())
            input_data[index] = 1
    prediction = anomaly_model.predict([input_data])
    is_anomaly = True if prediction[0] == -1 else False
    return {"is_anomaly": is_anomaly}

@app.post("/predict-resources")
def predict_resources_detailed(request: ResourceRequest):
    """Calculates resource demand vs. supply for an outbreak in a specific location."""
    outbreak_location = (request.lat, request.lon)
    SEARCH_RADIUS_KM = 20 # Search radius for hospitals in a dense city like Gurgaon

    df_hospitals['distance'] = df_hospitals.apply(
        lambda row: haversine((row['lat'], row['lon']), outbreak_location, unit=Unit.KILOMETERS),
        axis=1
    )
    nearby_hospitals = df_hospitals[df_hospitals['distance'] <= SEARCH_RADIUS_KM]

    if nearby_hospitals.empty:
        return {"error": f"No hospitals found within a {SEARCH_RADIUS_KM}km radius."}

    required_icu_beds = request.case_count // 10 if "dengue" in request.disease.lower() else request.case_count // 20
    demand_summary = f"Predicted demand for {request.case_count} {request.disease} cases: {required_icu_beds} ICU beds."
    
    total_icu_available = nearby_hospitals['icu_beds_available'].sum()
    supply_summary = f"Total availability in {len(nearby_hospitals)} nearby hospitals: {total_icu_available} ICU beds."
    
    icu_shortfall = required_icu_beds - total_icu_available
    action_alert = f"CRITICAL ICU bed shortfall of {icu_shortfall}." if icu_shortfall > 0 else "ICU bed capacity is sufficient."
    
    hospitals_for_map = nearby_hospitals[['hospital_name', 'lat', 'lon', 'icu_beds_available']].to_dict('records')

    return {
        "demand_summary": demand_summary,
        "supply_summary": supply_summary,
        "action_alert": action_alert,
        "nearby_hospitals": hospitals_for_map
    }