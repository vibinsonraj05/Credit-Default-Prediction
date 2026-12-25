# Credence Credit Default Prediction Dashboard

React + Vite frontend for the project’s Flask credit risk API.

## Run locally

1. Keep the private `dummy_user_credentials.csv` at `backend/local_data/dummy_user_credentials.csv`. It is excluded by the project `.gitignore`; it must contain `ID`, `username`, and hashed `password_hash` columns. To migrate the existing local file while keeping the same login passwords, run `python migrate_credentials.py` from the `backend` directory.

2. Start the Flask API from the `backend` directory in a separate terminal:

   ```powershell
   python app.py
   ```

   The API loads `backend/smote_model.pkl` and `backend/dataset/UCI_Credit_Card.csv` and listens on `http://127.0.0.1:5000`.

3. Start the frontend from this directory (`frontend/frontend`):

   ```powershell
   npm install
   npm run dev
   ```

4. Open the local URL printed by Vite and sign in with a username and password from the supplied CSV. Flask matches the account ID to the same ID in `backend/dataset/UCI_Credit_Card.csv`, runs the SMOTENC model, and returns that customer’s prediction. The browser receives no password or full customer record. Open **My prediction** for your score and the overall portfolio comparison. Open **Risk guidance** for what the result may mean, steps to take, and ways to stay aware.

The API base URL defaults to `http://127.0.0.1:5000` during development. For production, set `VITE_API_URL` to the public Flask backend URL in Vercel's project environment settings, then redeploy:

```text
VITE_API_URL=https://your-backend-host.example.com
```

## Production build

```powershell
npm run build
npm run preview
```

Login state and prediction history are kept in browser memory for the current session. The Analytics page labels the monthly activity series as illustrative; dataset counts and model feature importance come from the supplied project data/model. The Model Performance page shows offline baseline metrics, not live production monitoring.
