## Credit Risk & Receivables Optimization System

A machine learning-based system for predicting credit risk and optimizing receivables management. This project combines data engineering, feature engineering, and machine learning to build a production-ready credit risk assessment platform.

## 📋 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Data Pipeline](#data-pipeline)
- [Model Details](#model-details)
- [Dashboard](#dashboard)
- [Notebooks](#notebooks)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This system predicts credit default risk for receivables using XGBoost machine learning models. It provides:
- Automated data preprocessing and feature engineering
- A trained XGBoost classifier for risk prediction
- A Streamlit dashboard for real-time risk scoring
- SQL-based feature engineering capabilities
- A/B testing framework for strategy evaluation

The model achieves high predictive performance using advanced feature engineering on credit risk datasets.

## ✨ Key Features

- **Risk Scoring**: Predict default probability for new customers
- **Feature Engineering**: Automated creation of predictive features from raw data
- **Model Training**: XGBoost-based classifier with cross-validation
- **Interactive Dashboard**: Streamlit web interface for risk assessment
- **A/B Testing Framework**: Evaluate different receivables strategies
- **SQL Integration**: Feature extraction and data queries
- **Forecast Capabilities**: Time-series forecasting for risk metrics

## 📁 Project Structure

```
.
├── README.md                      # Project documentation
├── requirements.txt               # Python dependencies
├── app/
│   └── dashboard.py              # Streamlit dashboard application
├── data/
│   ├── raw/                      # Raw input data
│   ├── processed/                # Processed data after pipeline
│   └── archive/                  # Historical data
├── models/                       # Trained model artifacts
├── notebooks/                    # Jupyter notebooks for analysis
│   ├── 01_eda.ipynb             # Exploratory Data Analysis
│   ├── 02_feature_engineering.ipynb  # Feature creation
│   ├── 03_modeling.ipynb        # Model training and evaluation
│   └── 04_strategy_simulation.ipynb  # A/B testing simulation
├── sql/
│   ├── schema.sql               # Database schema definition
│   └── feature_queries.sql      # Feature extraction queries
└── src/                         # Source code
    ├── data_pipeline.py         # Data loading and preprocessing
    ├── features.py              # Feature engineering functions
    ├── train.py                 # Model training script
    ├── evaluate.py              # Model evaluation metrics
    ├── ab_testing.py            # A/B testing framework
    └── forecasting.py           # Time-series forecasting

```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- PostgreSQL (optional, for SQL features)

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Credit Risk ML"
   ```

2. **Create virtual environment**
   ```bash
   python -m venv env
   ```

3. **Activate virtual environment**
   - Windows:
     ```bash
     env\Scripts\Activate.ps1
     ```
   - macOS/Linux:
     ```bash
     source env/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 💡 Usage

### Training the Model

```bash
python src/train.py
```

This script:
- Loads raw credit risk data
- Applies preprocessing and feature engineering
- Trains an XGBoost classifier
- Saves the model to `models/xgboost_model.pkl`
- Reports ROC-AUC performance metric

### Running the Dashboard

```bash
streamlit run app/dashboard.py
```

Then open http://localhost:8501 in your browser.

**Dashboard Features:**
- Upload CSV file with customer data
- Get real-time risk scores
- View risk distribution charts
- Identify high-risk customers

### Evaluation

```bash
python src/evaluate.py
```

Generates comprehensive model evaluation metrics including:
- Confusion matrix
- Precision, recall, F1-score
- ROC-AUC curve
- Feature importance

## 📊 Data Pipeline

The data pipeline (`src/data_pipeline.py`) handles:

1. **Data Loading**: Reads from CSV files in `data/raw/`
2. **Cleaning**: Handles missing values and duplicates
3. **Normalization**: Standardizes numerical features
4. **Encoding**: Converts categorical variables
5. **Output**: Saves processed data to `data/processed/`

### Input Format

Expected CSV columns include customer information and historical payment data:
- Customer ID
- Credit variables (credit limits, balances, etc.)
- Payment history
- Default indicator (target variable)

## 🤖 Model Details

**Algorithm**: XGBoost Classifier

**Key Parameters**:
- Objective: Binary classification (default/no-default)
- Evaluation Metric: Logloss
- Train/Test Split: 80/20
- Random State: 42

**Performance**:
- Uses ROC-AUC as primary metric
- Optimized for recall to catch high-risk customers

## 📈 Dashboard

The Streamlit dashboard provides:

- **File Upload**: Load customer data in CSV format
- **Risk Scoring**: Automatic prediction on uploaded data
- **Visualization**: Risk score distribution chart
- **Alerts**: Flagged high-risk customers (score > 0.7)
- **Export**: View and analyze predictions

## 📓 Notebooks

### 01_eda.ipynb
Exploratory Data Analysis:
- Data distribution and statistics
- Missing value analysis
- Correlation analysis
- Feature distributions

### 02_feature_engineering.ipynb
Feature Creation:
- Domain-specific feature engineering
- Ratio and interaction features
- Time-based features
- Feature scaling and selection

### 03_modeling.ipynb
Model Development:
- Model training and tuning
- Cross-validation results
- Hyperparameter optimization
- Performance evaluation

### 04_strategy_simulation.ipynb
A/B Testing:
- Simulation of receivables strategies
- Impact analysis of risk thresholds
- Cost-benefit analysis
- Strategy recommendations

## 🔧 Dependencies

Key packages used:
- **pandas**: Data manipulation
- **numpy**: Numerical operations
- **scikit-learn**: ML utilities and preprocessing
- **xgboost**: Gradient boosting classifier
- **matplotlib/seaborn**: Data visualization
- **streamlit**: Web dashboard framework
- **sqlalchemy**: Database ORM
- **psycopg2**: PostgreSQL adapter

See `requirements.txt` for full list.

## 📝 Contributing

Contributions are welcome! Please:

1. Create a feature branch (`git checkout -b feature/improvement`)
2. Commit changes (`git commit -am 'Add improvement'`)
3. Push to branch (`git push origin feature/improvement`)
4. Submit a Pull Request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👤 Contact & Support

For questions or issues, please open an issue on the repository.
