# 🏠 HomeValue AI – Intelligent Real Estate Price Prediction System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue.svg" />
  <img src="https://img.shields.io/badge/Framework-Flask-green.svg" />
  <img src="https://img.shields.io/badge/ML-Scikit--Learn-orange.svg" />
  <img src="https://img.shields.io/badge/Model-Random%20Forest-brightgreen.svg" />
  <img src="https://img.shields.io/badge/Status-Completed-success.svg" />
</p>

---

## 📌 Overview

**HomeValue AI** is a machine learning-powered web application that predicts real estate prices across major Indian cities. It uses a **Random Forest Regression model** to estimate house prices based on user inputs like city, locality, area, BHK, and bathrooms.

This project demonstrates a **complete end-to-end ML pipeline**:
➡ Data Collection → Preprocessing → Model Training → Deployment → Web Interface

---

## 🚀 Features

* 📊 Real-time property price prediction
* 🏙️ Multi-city support
* 🧠 ML model (Random Forest)
* 🔄 Dynamic dropdown (city → locality)
* 🌐 Flask API backend
* 🎨 Responsive frontend UI
* 📈 Model performance tracking

---

## 📸 Screenshots

### 🏠 Home Page

[Home1](Images/Homepage1.png)

[Home2](Images/HomePage2.png)

[Home3](Images/Homepage3.png)

### 📊 Prediction Page

[prediction page](Images/Predict.png)

### 📈 Model Metrics

[Model Metrics](Images/ModelMetrics.png)

---

## 🧠 How It Works

1️⃣ User enters property details
2️⃣ Frontend sends request to Flask API
3️⃣ Backend encodes input data
4️⃣ Model predicts price
5️⃣ Result displayed on UI

---

## 🛠️ Tech Stack

| Technology   | Usage           |
| ------------ | --------------- |
| Python       | Core            |
| Flask        | Backend         |
| Scikit-learn | ML Model        |
| Pandas       | Data processing |
| NumPy        | Numerical ops   |
| HTML/CSS/JS  | Frontend        |

---
```
📂 Project Structure 
HomeValue AI/
│
├── static/                     # Frontend static files
│   ├── css/
│   │   └── style.css           # Styling for UI
│   │
│   └── js/
│       ├── main.js             # General frontend logic
│       └── predict.js          # Handles prediction requests (API calls)
│
├── templates/                 # HTML templates (Flask Jinja2)
│   ├── base.html              # Common layout (navbar, footer)
│   ├── index.html             # Home page
│   ├── predict.html           # Prediction page (user inputs)
│   └── about.html             # Project description page
│
├── app.py                     # Main Flask application (API + routes)
│
├── model.py                   # Model loading & prediction logic
│
├── generate_data.py           # Script to generate dataset (optional)
│
├── dataset.csv                # Training dataset
├── test.csv                   # Testing dataset
│
├── model.pkl                  # Trained ML model (Random Forest)
├── city_encoder.pkl           # Encoder for city column
├── locality_encoder.pkl       # Encoder for locality column
│
├── city_locality_map.json     # Mapping for dynamic dropdown (city → locality)
├── model_metrics.json         # Stores model performance (R², MAE)
│
├── requirements.txt           # Required Python libraries
│
└── README.md                  # Project documentation
```
---

## 📊 Dataset Format

| city   | locality | area | bhk | bathroom | price    |
| ------ | -------- | ---- | --- | -------- | -------- |
| Mumbai | Bandra   | 1200 | 2   | 2        | 18500000 |
| Delhi  | Dwarka   | 1100 | 2   | 2        | 9000000  |

---

## 📈 Model Performance

* ✅ R² Score: **99.3%**
* 📉 MAE: **₹1 Lakh**
* 🌳 Algorithm: Random Forest

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/HomeValue-AI.git
cd HomeValue-AI
pyrhon -m pip install -r requirements.txt
python app.py
```

---

## 🔌 API Usage

### Endpoint:

```
POST /predict_price
```

### Input:

```json
{
  "city": "Mumbai",
  "locality": "Bandra",
  "area": 1200,
  "bhk": 2,
  "bathroom": 2
}
```

### Output:

```json
{
  "predicted_price": "₹1.85 Cr"
}
```
---

# 📊 Architecture Diagram (for PPT)

```
[ User Input (Frontend UI) ]
            ↓
[ JavaScript (predict.js) ]
            ↓
[ Flask API (app.py) ]
            ↓
[ Data Encoding ]
            ↓
[ ML Model (Random Forest) ]
            ↓
[ Prediction Output ]
            ↓
[ Display on UI ]
```

---

## 🎯 Use Cases

* Real estate price estimation
* ML learning project
* Academic submission

---

## 🔮 Future Scope

* Live data integration
* Deep learning models
* Cloud deployment
* User login system

---

## 👨‍💻 Author

**Gaurav**
B.Tech Student 

---

⭐ Star this repo if you found it useful!
