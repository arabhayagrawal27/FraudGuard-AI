# 🛡️ FraudGuard AI – Intelligent Financial Fraud Detection

FraudGuard AI is an interactive machine learning-powered web application built with **Streamlit** that evaluates financial transactions for potential fraud risk. It uses a trained Scikit-learn model to generate fraud probability scores, classify transaction risk levels, and identify suspicious transaction patterns.

## 🚀 Key Features

- **Fraud Risk Prediction:** Predicts potential fraudulent transactions using a trained ML model.
- **Probabilistic Risk Scoring:** Calculates fraud probability and assigns LOW, MEDIUM, HIGH, or CRITICAL risk levels.
- **Transaction Validation:** Validates numerical inputs and checks transaction balance consistency.
- **Interactive Risk Odometer:** Displays fraud probability through a dynamic visual gauge.
- **Transaction Summary:** Presents prediction results, risk levels, and screening insights.
- **CSV Report Export:** Allows users to download transaction screening results.
- **Input Validation:** Handles invalid, negative, and non-finite numerical values.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit, HTML, CSS, JavaScript
- **Machine Learning:** Scikit-learn
- **Data Processing:** Pandas
- **Model Serialization:** Joblib

## ⚙️ How It Works

1. Users enter transaction details, including transaction type and amount.
2. Sender and receiver balances are provided before and after the transaction.
3. The application validates inputs and performs balance-consistency checks.
4. The trained ML pipeline evaluates the transaction.
5. Fraud probability and risk classification are displayed.
6. Users can download the transaction screening report as a CSV file.

## 📊 Risk Classification

| Risk Level | Description |
|---|---|
| LOW | Low predicted fraud probability |
| MEDIUM | Moderate predicted fraud probability |
| HIGH | Elevated predicted fraud probability |
| CRITICAL | Very high predicted fraud probability |

*Risk thresholds are determined by the application's configured classification logic.*


## 🖥️ Application Screenshots

### 1. Fraud Risk Predictor Dashboard

![FraudGuard AI Risk Predictor](screenshots/risk%20predictor.png)

### 2. Transaction Details & Risk Analysis

![FraudGuard AI Transaction Details](screenshots/transaction%20details.png)



## 💻 Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/FraudGuard-AI.git
cd FraudGuard-AI
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Run the application**

```bash
streamlit run app.py
```

## 📁 Project Structure

```text
FraudGuard-AI/
├── fraud_detection.py
├── fraud_detection_pipeline.pkl
├── screenshots/
│   ├── risk predictor.png
│   └── transaction details.png
├── Real-time fraud detection.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

*Adjust the project structure above to match your actual repository.*

## ⚠️ Disclaimer

FraudGuard AI is an experimental machine learning-based screening tool intended for educational and demonstration purposes. Its predictions should not be treated as definitive proof of fraudulent activity or used as the sole basis for financial decisions.


## 📊 Dataset Credit

The model was trained using the **Fraud Detection Dataset** available on Kaggle:

* **Source:** [Kaggle – Fraud Detection Dataset](https://www.kaggle.com/datasets/amanalisiddiqui/fraud-detection-dataset)
* **Note:** The raw dataset file (`AIML Dataset.csv`) is excluded from this repository via `.gitignore` due to its size.

## 👨‍💻 Author

**Arabhay Agrawal**

GitHub: [Arabhay Agrawal](https://github.com/arabhayagrawal27)

---

⭐ If you find this project interesting, consider giving the repository a star