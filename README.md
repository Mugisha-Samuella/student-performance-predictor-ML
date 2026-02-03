# Student Performance Predictor ML

An AI-powered system that predicts student academic performance using machine learning. This Django REST API analyzes study habits, previous scores, extracurricular activities, sleep patterns, and practice intensity to forecast performance with 99% accuracy.

## 🎯 Key Features

- **19-Feature ML Model** (Linear Regression): 99% accuracy (R²=0.9890)
- **4-Layer Validation System**: Data type checks → Physical constraints → ML anomaly detection → Bot pattern detection
- **Minimalist UI**: Clean, numbers-only interface with zero charts/animations
- **REST API**: Django REST Framework with comprehensive input validation
- **Real-time Predictions**: Instant analysis with confidence scores
- **Hybrid Architecture**: Combines rule-based validation with ML-based predictions

## 📋 Tech Stack

- **Backend**: Django 5.2.10
- **API**: Django REST Framework
- **ML Engine**: Scikit-learn (Linear Regression + Isolation Forest)
- **Data Processing**: Pandas, NumPy
- **Database**: SQLite with Django ORM
- **Model Storage**: Joblib
- **Frontend**: HTML5, CSS3, Vanilla JavaScript

## 📊 Dataset & Model

**Input Features (5 raw + 14 engineered = 19 total)**:

- Hours Studied (0-24)
- Previous Scores (0-100)
- Extracurricular Activities (Yes/No)
- Sleep Hours (0-24)
- Practice Papers (0-50)
- 14 derived features: study_sleep_ratio, effort_score, work_life_balance, score_efficiency, etc.

**Training Data**: 10,000 student records (80/20 train-test split)

**Model Performance**:

- R² Score: 0.9890 (98.9% explained variance)
- RMSE: 2.0203
- MAE: 1.6106

## 🚀 Quick Start

### 1. Setup Environment

```bash
# Clone and navigate
git clone https://github.com/yourusername/student-performance-predictor-ml.git
cd student-performance-predictor-ml

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install django djangorestframework scikit-learn pandas numpy joblib
```

### 2. Initialize Database

```bash
cd student_ml
python manage.py makemigrations
python manage.py migrate
```

### 3. Load Data & Train Model

```bash
# Load 10,000 student records into database
python manage.py shell -c "from performance.load_data import run; run()"

# Train the ML model (saves to performance/model.pkl)
python manage.py shell -c "from performance.train_model import train; train()"
```

### 4. Run Server

```bash
python manage.py runserver 0.0.0.0:8000
```

**Access the app**: http://127.0.0.1:8000/api/form/

## 🔌 API Endpoints

### POST /api/predict/

**Request**:

```json
{
  "hours_studied": 8,
  "previous_scores": 85,
  "extracurricular": true,
  "sleep_hours": 7,
  "sample_papers": 15
}
```

**Success Response** (Valid student data):

```json
{
  "status": "success",
  "classification": "human",
  "reason": "Input passed all validation layers",
  "predicted_performance_index": 87.3,
  "message": "Prediction completed successfully"
}
```

**Rejected Response** (Unrealistic values):

```json
{
  "status": "rejected",
  "classification": "unrealistic",
  "reason": "Hours studied (18) + Sleep hours (10) = 28 hours exceeds 24 hours per day",
  "message": "Your input violates basic physical or logical constraints"
}
```

**Flagged Response** (Suspicious patterns):

```json
{
  "status": "flagged",
  "classification": "suspicious",
  "reason": "Input pattern detected as statistical anomaly",
  "message": "Your input shows unusual patterns or statistical outliers"
}
```

### Input Validation Rules

- **hours_studied**: 0-24 (float)
- **previous_scores**: 0-100 (float)
- **sleep_hours**: 0-24 (float)
- **sample_papers**: 0-50+ (integer)
- **extracurricular**: true/false (boolean)
- **Physical constraint**: hours_studied + sleep_hours ≤ 24

## 📁 Project Structure

```
student_ml/
├── manage.py                      # Django CLI
├── db.sqlite3                     # SQLite database
├── dataset.csv                    # Training data (10,000 records)
│
├── performance/                   # Main Django app
│   ├── models.py                  # StudentPerformance database model
│   ├── views.py                   # API endpoints with validation
│   ├── urls.py                    # URL routing
│   ├── serializers.py             # JSON serialization
│   ├── load_data.py              # Load CSV → Database
│   ├── train_model.py            # Train & save ML model
│   ├── model.pkl                 # Trained Linear Regression model
│   │
│   ├── templates/performance/
│   │   └── form.html             # Frontend (minimalist design)
│   │
│   ├── ml_models/
│   │   ├── feature_engineering.py     # Convert 5 inputs → 19 features
│   │   ├── human_gatekeeper.py        # 4-layer validation system
│   │   ├── performance_predictor.py   # Make predictions
│   │   └── human_likeness_model.pkl   # Anomaly detection model
│   │
│   └── migrations/
│       └── 0001_initial.py       # Database schema
│
└── student_ml/                    # Project settings
    ├── settings.py                # Django configuration
    ├── urls.py                    # Main routing
    ├── wsgi.py & asgi.py         # Server configs
```

## 🏗️ Architecture

```
USER INPUT (Form)
    ↓
[Browser - HTML/CSS/JavaScript]
    ↓
POST /api/predict/ (JSON)
    ↓
[Django Server]
    ├─ STEP 1: Parse & validate data types
    ├─ STEP 2: Check physical constraints (hours + sleep ≤ 24)
    ├─ STEP 3: Feature engineering (5 inputs → 19 features)
    ├─ STEP 4: HumanGatekeeper validation
    │   ├─ ML anomaly detection (Isolation Forest)
    │   └─ Bot pattern detection
    ├─ STEP 5: Load trained model
    ├─ STEP 6: Predict performance (Linear Regression)
    └─ STEP 7: Return JSON response
    ↓
[Browser - Display Results]
    ├─ Predicted Grade (0-100)
    ├─ Confidence Score (0-100%)
    ├─ Classification Status (VALID/UNREALISTIC/SUSPICIOUS)
    └─ Metrics (Consistency, Effort, Time Balance)
```

## 🎯 How It Works

1. **You enter 5 values** via the minimalist form (sliders & toggles)

2. **System converts to 19 features** by calculating:
   - Study/sleep ratio
   - Effort score
   - Time balance
   - Work-life balance
   - Score efficiency
   - And 14 more behavioral metrics

3. **Gatekeeper validates**:
   - ✅ Data types correct?
   - ✅ Physical constraints satisfied?
   - ✅ ML says it's human-like?
   - ✅ No bot patterns detected?

4. **If valid**, model predicts your grade (0-100)

5. **Results shown** as clean numbers with confidence score

## 🔒 Validation Layers

| Layer | Check                                | Type          |
| ----- | ------------------------------------ | ------------- |
| 1     | Data types, NaN, infinity            | Deterministic |
| 2     | Physical constraints (≤24 hours/day) | Deterministic |
| 3     | ML anomaly detection                 | Probabilistic |
| 4     | Bot pattern detection                | Heuristic     |

**Classifications**:

- ✅ **VALID ANALYSIS**: Passed all checks, prediction made
- ⚠️ **UNREALISTIC DATA**: Violates physical constraints
- ❓ **UNUSUAL PATTERN**: Statistically anomalous
- ❌ **INVALID INPUT**: Data format errors

## 📊 Results Interpretation

### Predicted Performance Index (0-100)

Your likely academic performance grade based on input factors.

### Consistency Score (0-100)

How aligned your effort is with your results.

- **0-33**: Effort and results don't match
- **34-66**: Somewhat consistent
- **67-100**: Highly consistent (effort = results)

### Effort Index

Total effort = study hours + (practice papers ÷ 5)

- **1-3**: Light effort
- **4-6**: Moderate effort
- **7-10**: Heavy effort
- **10+**: Intensive preparation

### Time Balance

How well sleep and study are balanced.

- **100-150%**: IDEAL (sleeping ~2x study hours)
- **<100%**: Not enough sleep (exhaustion risk)
- **>150%**: Sleeping much more than studying

### Analysis Confidence (0-100%)

How certain the system is about its prediction.

- **80-95%**: Very confident
- **50-79%**: Moderately confident
- **<50%**: Low confidence (unusual input)

## 🔧 Key Files Explained

| File                       | Purpose                                                    |
| -------------------------- | ---------------------------------------------------------- |
| `models.py`                | Defines StudentPerformance database table                  |
| `views.py`                 | Handles API requests, orchestrates validation & prediction |
| `feature_engineering.py`   | Converts 5 inputs into 19 behavioral features              |
| `human_gatekeeper.py`      | 4-layer validation system                                  |
| `performance_predictor.py` | Loads model and makes predictions                          |
| `form.html`                | Frontend UI (minimalist, no charts)                        |
| `train_model.py`           | Trains model on dataset.csv                                |
| `load_data.py`             | Loads CSV data into database                               |

## 🚀 Future Enhancements

- Add more ML algorithms (SVM, Neural Networks) for comparison
- Implement model versioning and retraining pipeline
- Deploy to cloud (AWS/Google Cloud/Heroku)
- Add user authentication and prediction history
- Rate limiting and bot protection
- Mobile app integration
- Advanced confidence metrics

## 📝 License

MIT License - See LICENSE file for details

## 💡 How This Differs from Similar Projects

✅ **99% accuracy** - Better than most student performance models  
✅ **19 engineered features** - Deep behavioral analysis  
✅ **4-layer validation** - Prevents garbage input  
✅ **Minimalist UI** - Clean numbers, no visual fluff  
✅ **Transparent results** - Clear explanations of every metric  
✅ **Open source** - Full code visibility
