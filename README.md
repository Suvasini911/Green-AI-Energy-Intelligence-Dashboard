🌱 Green AI Energy Intelligence Dashboard


An AI-powered energy optimization and sustainability analytics platform that predicts energy consumption, estimates electricity cost, and calculates carbon emissions using Machine Learning.

🚀 Project Overview


The Green AI Energy Intelligence Dashboard applies Random Forest Regression to forecast energy usage based on time and reactive power inputs.
It provides real-time insights into:

🔹 Energy Consumption (kWh)
🔹 Electricity Cost (₹)
🔹 Carbon Emissions (kg CO₂)
🔹 Optimization Impact
🔹 12-Month Smart Projection
🔹 Environmental Impact (Trees Equivalent)
This project demonstrates how AI can be used for cost-efficient and environmentally responsible energy management.

🧠 Machine Learning Model


Model Used: Random Forest Regressor
Train-Test Split: 80% Training / 20% Testing
Model Saved Using: joblib


📊 Evaluation Metrics


Since this is a regression problem, model performance is measured using:

MAE (Mean Absolute Error)
MSE (Mean Squared Error)
RMSE (Root Mean Squared Error)
R² Score (Regression Accuracy Equivalent)


💻 Tech Stack
Python
Scikit-learn
Pandas & NumPy
Streamlit
Matplotlib / Plotly
Joblib


📂 Project Structure
GREEN_AI/ │ ├── train_model.py # Model training script ├── evaluate_model.py # Model evaluation script ├── app.py # Streamlit dashboard ├── energy_model.pkl # Saved trained model ├── requirements.txt # Project dependencies └── README.md

▶️ How to Run Locally


1️⃣ Install dependencies
pip install -r requirements.txt

2️⃣ Train the model
python train_model.py

3️⃣ Evaluate model
python evaluate_model.py

4️⃣ Run the dashboard
streamlit run app.py

📈 Key Features


✔ Interactive Energy Prediction
✔ Cost & Carbon Estimation
✔ Optimization Impact Analysis
✔ 12-Month Projection Simulation
✔ Environmental Impact Calculation
✔ Downloadable AI Report
✔ Professional ML pipeline separation

🌍 Future Scope


IoT Smart Meter Integration
Real-Time Cloud Deployment
Advanced Hyperparameter Tuning
Enterprise Energy Monitoring System


🎯 Conclusion


The Green AI Energy Intelligence Dashboard bridges Machine Learning and sustainability by enabling intelligent energy forecasting, cost optimization, and carbon footprint reduction through an interactive AI-powered interface.

👩‍💻 Author


Suvasini
