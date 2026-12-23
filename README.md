# AeroWeather AI – AI-Based Smart Weather Forecasting Platform

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-3.1.3-green.svg)](https://flask.palletsprojects.com/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.8.0-orange.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

AeroWeather AI is an advanced, full-stack microclimate intelligence platform engineered for real-time atmospheric telemetry, multi-parameter machine learning predictions, and 7-day predictive forecasting across Indian cities and global coordinates.

---

## 🚀 Quick Start Guide (Windows 11 / VS Code)

### Option 1: Automatic 1-Click Launch
Double-click `run_project.bat` located in the root directory. It automatically locates your Python environment, verifies dependencies, and opens the server at **`http://127.0.0.1:5000`**.

### Option 2: Running via VS Code Terminal
1. Open the project root folder `D:\Minor_project` directly in VS Code.
2. Open the built-in terminal (`Ctrl + \``).
3. Run the application:
   ```powershell
   python app.py
   ```
   *(If your default system python is aliased to WindowsApps, use `C:\Users\daram\miniconda3\python.exe app.py` or run `run_project.bat`)*.
4. Access the web interface in your browser:
   👉 **`http://127.0.0.1:5000`**

---

## 🏗️ Project Architecture

```
AeroWeather-AI/
│
├── app.py                     # Primary Flask Web Server & API Gateway
├── run_project.bat            # Windows 1-click startup automation script
├── requirements.txt           # Verified Python production dependencies
├── Procfile                   # Cloud PaaS production startup entry point
├── .env.example               # Environment variables configuration template
├── .gitignore                 # Git ignore rules for cached artifacts & databases
├── README.md                  # Comprehensive platform documentation
│
├── .vscode/
│   └── settings.json          # Configured Miniconda Python interpreter for VS Code
│
├── config/                    # Application and runtime configurations
├── database/
│   ├── db.py                  # SQLite schema manager & Werkzeug password hashing
│   └── users.db               # SQLite database instance
│
├── data/
│   ├── raw/                   # Raw meteorological datasets
│   │   └── weather_data.csv
│   └── processed/             # Cleaned multi-parameter datasets
│       └── multi_param_weather_data.csv
│
├── models/
│   ├── weather_model.pkl      # Best-performing Multi-Parameter Gradient Boosting Model
│   └── model_metrics.json     # Quantitative benchmark metrics (MAE, RMSE, R²)
│
├── src/
│   ├── preprocessing/         # Feature engineering & Celsius unit conversion
│   │   └── preprocess.py
│   └── training/              # Multi-model benchmarking & validation pipeline
│       └── train.py
│
├── templates/
│   ├── index.html             # Command Center Dashboard with Dark/Light Mode
│   ├── login.html             # Secure user authentication interface
│   └── register.html          # New user registration portal
│
└── static/
    ├── css/                   # Stylesheets & visual design tokens
    └── js/                    # Client-side scripts
```

---

## 🧠 Machine Learning Model Benchmarking

The training pipeline evaluates multi-parameter atmospheric features including:
- **Average Temperature**
- **Maximum Temperature**
- **Minimum Temperature**
- **Dew Point** (Magnus-Tetens psychrometric calculation)
- **Relative Humidity**
- **Wind Speed**
- **Atmospheric Pressure**

### Model Comparison Results (Chronological 80/20 Validation):

| Algorithm | Mean Absolute Error (MAE) | Root Mean Squared Error (RMSE) | R² Score |
| :--- | :---: | :---: | :---: |
| **Gradient Boosting Regressor** | **1.15°C** | **1.56°C** | **95.27%** |
| Ridge Regression (Baseline) | 1.17°C | 1.58°C | 95.19% |
| Random Forest Regressor | 1.17°C | 1.60°C | 95.05% |

---

## 🌟 Key Features

1. **Multi-Parameter ML Predictions**: Next-day temperature predicted dynamically using actual atmospheric dimensions rather than single-variable extrapolation.
2. **Real-Time Geocoding**: Integrated with OpenStreetMap Nominatim for Indian towns, cities, and regions.
3. **IST Clock & Indian Date**: Real-time synchronized Indian Standard Time (`Asia/Kolkata`) telemetry.
4. **Theme Switcher**: Complete Dark Mode and Light Mode with persistence in `localStorage`.
5. **Secure Authentication**: User registration and login powered by SQLite and cryptographic password hashing (`generate_password_hash`).

---

## 🌐 Free Cloud Deployment (Render / Railway)

1. Push this repository to GitHub.
2. In **Render** ([render.com](https://render.com)):
   - Create a new **Web Service**.
   - Connect your GitHub repository.
   - Set Build Command: `pip install -r requirements.txt`
   - Set Start Command: `gunicorn app:app`
   - Add environment variable `SECRET_KEY`.
