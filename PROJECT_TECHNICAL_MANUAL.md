# AeroWeather AI – Complete Technical Manual & Project Documentation

## 1. Project Identification
* **Project Name**: AeroWeather AI – AI-Based Smart Weather Forecasting Platform
* **Classification**: Minor Project in Computer Science & Artificial Intelligence / Machine Learning
* **Repository Path**: `D:\Minor_project`
* **Target Execution Environment**: Windows 10/11, macOS, Linux (Python 3.10 - 3.13)

---

## 2. Executive Summary
AeroWeather AI is an intelligent full-stack meteorological dashboard that bridges real-time observational weather APIs with trained machine learning regressors. Beyond standard weather reports, AeroWeather AI leverages trained algorithms to forecast multi-day temperature and atmospheric trends, presented via a glassmorphic dashboard with dual-theme styling, multi-language localization, and user profile management.

---

## 3. Technology Stack & Component Justifications
* **Python (3.11 / 3.13)**: Core programming language for data preprocessing, model training, and web backend.
* **Flask Micro-Framework**: Lightweight, low-latency WSGI routing and session state management.
* **Scikit-Learn**: Modeling pipeline for regression algorithms (Ridge, Random Forest, Gradient Boosting).
* **Pandas & NumPy**: High-performance array operations, data cleaning, and lag feature creation.
* **Joblib**: Fast disk serialization and deserialization of the trained machine learning pipeline.
* **SQLite 3**: Embedded relational database for storing user accounts, hashed credentials, and avatar paths.
* **OpenStreetMap Nominatim API**: Open geocoding service translating text queries to geographic coordinates without API keys.
* **wttr.in Weather API**: Real-time meteorological service providing JSON-formatted telemetry.
* **Chart.js**: Dynamic HTML5 canvas library rendering interactive temperature trajectory charts.
* **Cropper.js**: Client-side image cropping engine enabling circular profile adjustments (pan, zoom, rotate).

---

## 4. Dataset Examination
* **File Location**: `data/raw/weather_data.csv` (and root `weather_data.csv`)
* **Format**: Comma-Separated Values (CSV)
* **Total Records**: 5,012 rows
* **Total Columns**: 19 raw meteorological features
* **Missing Values**: 0 nulls across all features
* **Duplicate Rows**: 0 duplicates
* **Preprocessed File**: `data/processed/multi_param_weather_data.csv` (5,011 rows)
* **Target Label**: `Next_Day_Temp` ($T_{t+1}$) created using 1-step chronological lag shifting.
* **Feature Vector $\mathbf{X}$**:
  1. `Avg Temperature` (°C)
  2. `Max Temperature` (°C)
  3. `Min Temperature` (°C)
  4. `Avg Dew Point` (°C)
  5. `Avg Humidity` (%)
  6. `Avg Wind Speed` (km/h)
  7. `Avg Pressure` (hPa)

---

## 5. Machine Learning Benchmarks & Mathematical Principles
Evaluated across an 80/20 chronological train-test split (4,008 train / 1,003 test samples):

| Model Name | MAE | RMSE | $R^2$ Score | Status |
|---|:---:|:---:|:---:|:---:|
| **Ridge Regression (Baseline)** | 1.172 °C | 1.575 °C | 95.19% | Evaluated |
| **Random Forest Regressor** | 1.170 °C | 1.597 °C | 95.05% | Evaluated |
| **Gradient Boosting Regressor** | **1.154 °C** | **1.562 °C** | **95.27%** | **Deployed Winner** |

### Mathematical Principles of Gradient Boosting
Gradient Boosting minimizes a squared-error loss function $L(y, F(x)) = \frac{1}{2}(y - F(x))^2$ by iteratively training decision tree base learners $h_m(x)$ on pseudo-residuals $r_{im} = y_i - F_{m-1}(x_i)$.
Updates apply a shrinkage learning rate $\eta = 0.08$:
$$F_m(x) = F_{m-1}(x) + \eta \cdot h_m(x)$$
Final prediction:
$$\hat{y} = F_0(x) + \sum_{m=1}^{100} 0.08 \cdot h_m(x)$$

---

## 6. System Architecture & Data Flow

```
User Query (Frontend)
       │
       ▼
Flask Backend Router (`app.py`)
       │
       ├─► Nominatim OpenStreetMap Geocoder (Coordinates Resolution)
       │
       ├─► wttr.in Meteorological API (JSON Telemetry Fetch)
       │
       ├─► Feature Vector Transformer (`build_feature_vector()`)
       │
       ├─► Gradient Boosting Inference Engine (`weather_model.pkl`)
       │
       ▼
Jinja2 Dynamic Dashboard (`index.html`) + Chart.js Trajectory Rendering
```

---

## 7. User Authentication & Profile Management System
* **Database**: `database/users.db` managed via `database/db.py`.
* **Security**: Passwords hashed using PBKDF2 with SHA-256 (`werkzeug.security.generate_password_hash`).
* **Navigation**: User badge on the dashboard (`.user-profile-badge`) wraps user avatar and username in an interactive link to `/profile`.
* **Cropper.js Pipeline**:
  1. User selects image from local storage.
  2. Modal opens with circular mask, zoom, pan, and 90° rotation.
  3. "Apply Crop" generates Base64 data URL.
  4. Form submits payload to `POST /profile`.
  5. Flask backend decodes Base64, validates size (< 5MB), saves to `static/uploads/profiles/`, and updates the user record and session.

---

## 8. Verification & Test Suite Summary
An 11-step automated verification suite was run against the system, testing:
1. Unauthenticated route protection (redirects to `/login`).
2. New user registration.
3. User login and session state generation.
4. Dashboard clickable profile link visibility.
5. Profile data population on `/profile`.
6. Username and email updates.
7. Base64 cropped image upload and disk storage.
8. Password change confirmation matching.
9. Password updating and re-authentication.
10. Avatar removal and reset.
11. Weather prediction regression testing.

**Result**: All 11 test cases passed successfully.
