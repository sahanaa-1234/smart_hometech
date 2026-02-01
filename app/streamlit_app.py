import sys
import os
import streamlit as st
import pandas as pd

# ensure project root on path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from ml.predict import predict_for_hour, predict_next_hour
from expert.rules_engine import ExpertSystem

st.set_page_config(page_title='Smart Home Energy Optimizer', layout='wide')
st.title('Smart Home Energy Optimization System (Demo)')

st.markdown("""This demo uses a **Machine Learning model** and a **Rule-Based Expert System**  
to recommend optimal appliance schedules and predict energy consumption for a chosen hour.""")

col1, col2 = st.columns(2)

with col1:
    st.subheader('Predicted Consumption')
    hour = st.slider('Hour to predict (0–23)', 0, 23, (pd.Timestamp.now().hour + 1) % 24)
    model_path = os.path.join(os.path.dirname(__file__), '..', 'ml', 'energy_model.joblib')
    model_path = os.path.abspath(model_path)
    if not os.path.exists(model_path):
        st.error(f"ML model missing! Train with: python ml/train_model.py --input data/sample_consumption.csv --model ml/energy_model.joblib")
    else:
        try:
            val = predict_for_hour(hour, model_path=model_path)
            st.metric('Predicted Consumption (W)', int(val))
        except Exception as e:
            st.error(f"Prediction error: {e}")

with col2:
    st.subheader('Expert System Recommendation')
    appliance = st.selectbox('Select appliance', ['AC','WASHING_MACHINE','FRIDGE','LIGHTS','TV','OVEN'])
    override = st.checkbox('User override (force run)')
    es = ExpertSystem()
    ts = pd.Timestamp.now().replace(hour=hour)
    rec, reason = es.should_delay(appliance, ts, user_override=override)
    if rec == 'DELAY':
        st.warning(f"Recommendation: DELAY — {reason}")
    else:
        st.success(f"Recommendation: RUN NOW — {reason}")

st.markdown('---')
st.subheader('Usage Notes')
st.write('1. Generate synthetic data: python data/generate_sample_data.py --output data/sample_consumption.csv --rows 1000')
st.write('2. Train model: python ml/train_model.py --input data/sample_consumption.csv --model ml/energy_model.joblib')
st.write('3. Run: streamlit run app/streamlit_app.py')
