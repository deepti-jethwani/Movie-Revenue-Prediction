# 🎬 Movie Revenue Prediction using Machine Learning + Streamlit

<p align="left">
  <img src="https://img.shields.io/badge/Python-3.10-blue">
  <img src="https://img.shields.io/badge/Streamlit-App-orange">
  <img src="https://img.shields.io/badge/Scikit--Learn-ML-green">
  <img src="https://img.shields.io/badge/XGBoost-Gradient%20Boosting-red">
  <img src="https://img.shields.io/badge/Random%20Forest-Ensemble%20Model-yellow">
</p>

This project predicts **movie box office revenue** using machine learning models trained on the TMDB 5000 Movies dataset.  
It includes data preprocessing, feature engineering, model comparison, evaluation, and deployment using a Streamlit web app.

---

## 📊 Dataset

**TMDB 5000 Movies Dataset**  
Source: https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata

Contains:

- Budget  
- Revenue  
- Popularity  
- Runtime  
- Genres  
- Keywords  
- Release date  

*Dataset is not included in this repo to keep it lightweight and respect licensing.*

---

## 🧹 Data Preprocessing & Feature Engineering

- Converted JSON-like fields (`genres`, `keywords`) into counts  
- Extracted release month  
- Created:
  - **movie_age = 2024 - release_year**
  - **ROI = (revenue - budget) / budget**
- Removed unnecessary columns  
- Handled missing values  

### **Final features used:**

- Budget  
- Popularity  
- Runtime  
- Release month  
- Movie age  
- ROI  
- Genre count  
- Keyword count  

---

## 🤖 Machine Learning Models

Three models were trained and compared:

### 🔹 Linear Regression  
Baseline model assuming linear relationships.

### 🔹 Random Forest Regressor  
Ensemble of trees capturing non-linear patterns.  
➡️ **Best-performing model**

### 🔹 XGBoost Regressor  
Gradient boosting model with strong performance on tabular data.

---

## 📈 Model Evaluation

Metrics used:

- **R² Score** — variance explained  
- **MAE** — average prediction error  
- **RMSE** — penalizes large errors  

### 🏆 Model Comparison

| Model              | R² Score | MAE | RMSE |
|-------------------|---------|-----|------|
| **Random Forest** | Highest | Lowest | Lowest |
| XGBoost           | Good    | Moderate | Moderate |
| Linear Regression | Lowest  | Highest | Highest |

➡️ **Random Forest selected for deployment.**

---

## 🚀 Streamlit App

The app (`movie_revenue_app.py`) predicts revenue based on:

- Budget  
- Popularity  
- Runtime  
- Release month  
- Movie age  
- ROI  
- Genre count  
- Keyword count  

### Run the app:

```bash
pip install -r requirements.txt
streamlit run movie_revenue_app.py
```

---

## 📂 Project Structure

```
movie-revenue-prediction/
│── movie_revenue_app.py
│── movie_revenue_model.pkl
│── Movie Revenue prediction.ipynb
│── requirements.txt
│── README.md
│── .gitignore
```

---

## 💡 Future Improvements

- Hyperparameter tuning (GridSearchCV / RandomizedSearchCV)  
- Add cast & director popularity features  
- Merge IMDB + TMDB datasets  
- Deploy the app on Streamlit Cloud or HuggingFace Spaces  
- Add SHAP value explanations for model interpretability  
- Train LightGBM / CatBoost for further comparison  

---

## 🏁 Conclusion

This project demonstrates a complete ML workflow from data preprocessing to model deployment.  
The **Random Forest Regressor** delivered the best performance and powers the final prediction model.

If you found this project helpful, feel free to ⭐ star the repo!
