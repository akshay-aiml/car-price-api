🚗 Car Price Prediction API

A Machine Learning–powered web application that predicts used car prices using a trained Random Forest model.

Built with:
- FastAPI (Backend API)
- Scikit-learn (ML Model)
- Pandas (Preprocessing)
- Streamlit (Frontend UI)

## 📁 Project Structure

```
car-price-api/
│
├── app/
│   ├── main.py              # FastAPI application
│   ├── model.py             # Model loading + preprocessing
│   ├── schema.py            # Pydantic request/response models
│   ├── streamlit_app.py     # Streamlit frontend
│
├── random_forest_model.pkl  # Trained ML model
├── feature_columns.pkl      # Training feature columns
├── requirements.txt
└── README.md
```

⚙️ Setup Instructions

1️⃣ Clone the repository

git clone <your-repo-url>
cd car-price-api

2️⃣ Create virtual environment

python -m venv .venv

source .venv/bin/activate  

3️⃣ Install dependencies

pip install -r requirements.txt

🚀 Run the Backend (FastAPI)

Go inside the app folder:

cd app

uvicorn main:app --reload

API will run at:

http://127.0.0.1:8000

Swagger docs available at:

http://127.0.0.1:8000/docs

🖥 Run the Frontend (Streamlit)

Open a second terminal window.

From project root:

streamlit run app/streamlit_app.py

## 📦 API Endpoint

### POST `/predict`

### Example Request Body

```json
{
  "Car_Name": "Punch",
  "Year": 2020,
  "Present_Price": 5.59,
  "Kms_driven": 27000,
  "Fuel_Type": "Petrol",
  "Seller_Type": "Dealer",
  "Transmission": "Manual",
  "Owner": 1
}
```

### Example Response

```json
{
  "prediction": 4.87
}
```


🧠 How It Works

- Input is validated using Pydantic models
- Data is converted into a Pandas DataFrame
- Categorical features are one-hot encoded
- Feature columns are aligned with training columns
- Random Forest model predicts price
- Prediction is returned as JSON

⚠️ Important Notes

- Field names must exactly match training dataset column names.
- Enum values are case-sensitive.
- Ensure scikit-learn version matches the version used during model training.

📌 Future Improvements :-

- Add model versioning
- Add logging
- Dockerize the application
- Deploy to cloud (Render / Railway / AWS)
- Add model monitoring

http://localhost:8501

