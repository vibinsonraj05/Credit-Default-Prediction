# 💳 Credit Default Prediction

<p align="center">
  <img
    src="frontend/frontend/public/image.png"
    alt="Credit Default Prediction Dashboard"
    width="100%"
  />
</p>



<p align="center">
  Machine Learning Based Credit Risk Prediction System
</p>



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
pip install -r backend/requirements.txt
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
cd frontend/frontend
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

## Online deployment (Vercel + Render)

The React app is hosted separately from Flask. `VITE_API_URL` must be the public base URL of the Flask service; `127.0.0.1` is only the visitor's own computer after deployment.

### Backend on Render

1. Create a Render **Web Service** from this repository and set its root directory to `backend`. Use `pip install -r requirements.txt` as the build command and `gunicorn --bind 0.0.0.0:$PORT app:app` as the start command. Backend-specific settings are in `backend/render.yaml`.
2. Ensure `backend/smote_model.pkl` and `backend/dataset/UCI_Credit_Card.csv` are included. Keep the model's training-time scikit-learn and imbalanced-learn versions compatible with the installed runtime if joblib reports a version error.
3. Add a **secret file** named `dummy_user_credentials.csv` in Render and set `CREDIT_CREDENTIALS_CSV` to its mounted path (the blueprint uses `/etc/secrets/dummy_user_credentials.csv`). Do not commit this file or put it in a public dataset folder.
4. Set `CORS_ALLOWED_ORIGINS` to the exact Vercel origin, such as `https://your-project.vercel.app`. For a Vercel custom domain, include that origin too, comma separated. Origins include the scheme and have no trailing slash.
5. Deploy. The service health check is `https://YOUR-BACKEND-URL/health`; it returns `200` when the model, credentials file, and customer dataset exist, otherwise `503` with the missing paths.

The credentials CSV must have these columns and no plaintext password column:

```csv
ID,username,password_hash
1,customer-one,scrypt:...
```

`ID` must match an `ID` in `backend/dataset/UCI_Credit_Card.csv`. To convert the existing ignored local CSV while preserving the same passwords, run `python migrate_credentials.py` from the `backend` directory. It replaces `dummy_password` with PBKDF2 password hashes and keeps each ID and username. Upload that resulting CSV directly through the backend host's private secret-file interface. Do not stage or commit it. If adding a new account, hash the password with Werkzeug's `generate_password_hash` and add the resulting value under `password_hash`.

### Frontend on Vercel

1. Import the repository into Vercel and set the project root directory to `frontend/frontend`.
2. In **Settings → Environment Variables**, add `VITE_API_URL` with the deployed Flask base URL, for example `https://your-backend.onrender.com`. Add it for the Production environment (and Preview if needed). This is a public URL, not a secret; never put passwords, tokens, or private keys in `VITE_*` variables.
3. Redeploy the frontend after saving the variable because Vite embeds it during the build. The `.env.example` file shows the local development value; local `.env` files are ignored by Git.
4. Open the deployed site and sign in. Browser network errors usually mean the backend URL is wrong, Flask is not healthy, or the frontend origin is missing from `CORS_ALLOWED_ORIGINS`.

### Railway alternative

Deploy the same repository as a Python service with service root directory `backend`, build command `pip install -r requirements.txt`, and start command `gunicorn --bind 0.0.0.0:$PORT app:app`. Set `CREDIT_MODEL_PATH`, `CREDIT_CUSTOMERS_CSV`, `CREDIT_CREDENTIALS_CSV`, and `CORS_ALLOWED_ORIGINS` to paths/origins available to that service. Attach the private credentials file through Railway's supported volume or secret-file mechanism; do not store it in Git.

### Push and redeploy

After reviewing the changed files and confirming no credential CSV or `.env` file is staged, push normally:

```bash
git status --short
git add .gitignore README.md backend frontend/frontend/src/App.jsx frontend/frontend/src/api.js frontend/frontend/.env.example
git commit -m "Prepare credit prediction app for deployment"
git push
```

Render can deploy from the push automatically. In Vercel, use **Deployments → Redeploy** if it does not start a new deployment automatically. Do not use `git push --force`.

## 👨‍💻 Author

**Vibinson Raj**

GitHub: [https://github.com//vibinsonraj05](https://github.com/vibinsonraj05)

---



