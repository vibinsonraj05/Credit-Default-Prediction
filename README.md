# 💳 Credit Default Prediction

\<p align="center">   \<img src="[https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=1400](https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=1400)" alt="Financial Analytics Dashboard" width="100%" /> \</p>

\<p align="center">   \<b>Machine Learning Based Credit Risk Prediction System\</b> \</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.x-blue?logo=python](https://img.shields.io/badge/Python-3.x-blue?logo=python)" />
&#x20; \<img src="[https://img.shields.io/badge/React-Vite-61DAFB?logo=react](https://img.shields.io/badge/React-Vite-61DAFB?logo=react)" />
&#x20; \<img src="[https://img.shields.io/badge/Flask-Backend-black?logo=flask](https://img.shields.io/badge/Flask-Backend-black?logo=flask)" />
&#x20; \<img src="[https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange?logo=scikitlearn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange?logo=scikitlearn)" />
&#x20; \<img src="[https://img.shields.io/badge/Status-Development-success](https://img.shields.io/badge/Status-Development-success)" />
\</p>

## 📌 Project Overview

Credit Default Prediction is a machine learning-based application designed to predict whether a credit card customer is likely to default on their next payment.

The system analyzes customer information, credit limits, repayment history, bill amounts, and previous payment details to estimate the probability of credit default.

The project combines a machine learning model with a Flask REST API and a React frontend to provide an interactive credit risk prediction experience.

## 🎯 Objectives

- Predict the probability of credit card default.
- Analyze customer financial and repayment behavior.
- Identify potentially high-risk customers.
- Handle imbalanced data using SMOTENC.
- Evaluate machine learning models using multiple performance metrics.
- Build a web application for interactive predictions.

## ✨ Features

- Customer credit default prediction.
- Default probability estimation.
- Interactive React dashboard.
- Customer information input form.
- Machine learning integration using Flask API.
- Exploratory Data Analysis.
- Data preprocessing and cleaning.
- Class imbalance handling using SMOTENC.
- Threshold tuning for improved default detection.
- Model evaluation and performance analysis.

## 🛠️ Technologies Used

### Machine Learning & Data Analysis

| Technology       | Purpose                   |
| ---------------- | ------------------------- |
| Python           | Main programming language |
| Pandas           | Data manipulation         |
| NumPy            | Numerical operations      |
| Scikit-learn     | Machine learning          |
| Imbalanced-learn | SMOTENC                   |
| Matplotlib       | Data visualization        |

### Backend

| Technology      | Purpose                        |
| --------------- | ------------------------------ |
| Flask           | REST API                       |
| Flask-CORS      | Frontend-backend communication |
| Joblib / Pickle | Model loading                  |

### Frontend

| Technology   | Purpose                 |
| ------------ | ----------------------- |
| React.js     | User interface          |
| Vite         | Development environment |
| Axios        | API requests            |
| Lucide React | Icons                   |
| CSS          | Styling                 |

## 📂 Dataset

This project uses the **UCI Credit Card Default dataset**.

Dataset characteristics:

- Total original records: 30,000
- Predictive features: 23
- Target variable: `default.payment.next.month`

### Target Variable

| Value | Meaning    |
| ----- | ---------- |
| 0     | No Default |
| 1     | Default    |

### Dataset Features

The dataset contains information about:

- Customer credit limit.
- Gender.
- Education.
- Marital status.
- Age.
- Repayment status.
- Bill statement amounts.
- Previous payment amounts.

The target variable indicates whether the customer defaulted on the next month's payment.

## 🔄 Machine Learning Workflow

1. Dataset loading.
2. Data inspection and validation.
3. Data cleaning and preprocessing.
4. Exploratory Data Analysis (EDA).
5. Feature and target separation.
6. Train-test splitting.
7. Baseline Random Forest model training.
8. Handling class imbalance using SMOTENC.
9. Model evaluation.
10. Prediction threshold tuning.
11. Saving the trained model.
12. Flask API integration.
13. React frontend integration.

## 🤖 Machine Learning Model

The project uses the Random Forest classification algorithm.

Two model approaches are explored:

**1. Baseline Random Forest**

A Random Forest model trained on the original imbalanced training data.

**2. SMOTENC Random Forest**

A Random Forest model trained after applying SMOTENC to address class imbalance while accounting for categorical features.

### Baseline Model Performance

| Metric   |  Score |
| -------- | -----: |
| Accuracy | 79.71% |
| ROC-AUC  |  0.760 |

The baseline model achieves approximately 79.71% accuracy on the test dataset.

### Threshold Tuning

The SMOTENC model uses a tuned classification threshold of **0.40** instead of the default 0.50.

This adjustment aims to identify more potential default cases by increasing recall, while accepting additional false-positive predictions.

The threshold should be selected based on the business cost of missed defaults versus unnecessary risk alerts.

## 📊 Model Evaluation

The models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC-AUC Score
- ROC Curve

These metrics help assess the model's ability to distinguish between customers who default and those who do not.

## 🏗️ Project Structure

```text
Credit-Default-Prediction/
│
├── backend/
│   └── app.py
│
├── dataset/
│   └── cleaned_credit_data.csv
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── ...
│
├── test_dataset.py
├── data_analysis.py
├── data_preprocessing.py
├── eda_analysis.py
├── train_model.py
├── model_evaluation.py
├── smote_model.py
├── threshold_tuning.py
├── predict_customer.py
│
├── backend_model.pkl
├── smote_model.pkl
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Credit-Default-Prediction.git
```

Navigate into the project folder:

```bash
cd Credit-Default-Prediction
```

### 2. Create a Python Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

### 3. Install Python Dependencies

```bash
pip install pandas numpy scikit-learn imbalanced-learn matplotlib flask flask-cors joblib
```

### 4. Run the Flask Backend

Navigate to the backend folder:

```bash
cd backend
```

Start the server:

```bash
python app.py
```

The backend API will run at:

`http://127.0.0.1:5000`

### 5. Run the React Frontend

Open a new terminal and navigate to the frontend folder:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the local URL displayed in the terminal by Vite.

## 🔌 API Documentation

### Prediction Endpoint

**Method:** `POST`

**Endpoint:**

```text
http://127.0.0.1:5000/predict
```

The API accepts customer feature values as JSON and returns a default probability and classification.

### Example Response

```json
{
  "default_probability": 0.69,
  "prediction": 1,
  "risk_status": "Default Risk",
  "threshold": 0.4
}
```

*The response above is an illustrative example.*

## 🔮 Future Improvements

- Customer authentication and login.
- Individual customer prediction history.
- Admin dashboard.
- Model comparison and hyperparameter optimization.
- SHAP-based model explainability.
- Database integration.
- Cloud deployment.
- Improved model monitoring.

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes.

The predictions generated by this machine learning model are estimates and should not be used as the sole basis for real-world lending, credit approval, or financial decisions.

## 👨‍💻 Author

**YOUR NAME**

GitHub: [https://github.com//vibinsonraj05](https://github.com/vibinsonraj05)

---

\<p align="center">
&#x20; ⭐ If you find this project interesting, consider giving it a star!
\</p>
