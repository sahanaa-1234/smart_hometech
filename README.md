# Smart Home Energy Optimization System (Full)

This is a runnable scaffold for the Smart Home Energy Optimization System (Expert System + ML).

How to use:
1. Create and activate a virtual environment.
2. Install requirements: `pip install -r requirements.txt`
3. Generate sample data: `python data/generate_sample_data.py --output data/sample_consumption.csv --rows 1000`
4. Train model: `python ml/train_model.py --input data/sample_consumption.csv --model ml/energy_model.joblib`
5. Run app: `streamlit run app/streamlit_app.py`

Files:
- data/: data generator and sample CSV
- ml/: training & prediction
- expert/: rule-based expert system
- app/: Streamlit dashboard
