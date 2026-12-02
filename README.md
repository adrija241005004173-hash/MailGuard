
# 🛡️ MailGuard — SMS Spam Detection

MailGuard is a machine learning-based SMS spam detection application that classifies text messages as Spam or Ham (Not Spam).

It combines Natural Language Processing (NLP), Machine Learning and an interactive Streamlit interface to provide quick message classification.

## ✨ Features

- Classifies SMS messages as Spam or Ham.
- Uses Bag of Words for text feature extraction.
- Uses Logistic Regression for classification.
- Displays spam and ham prediction probabilities.
- Interactive dark-themed Streamlit interface.
- Clear message functionality and animated scanning effect.

## 🧠 Machine Learning Workflow

1. Data collection
2. Data cleaning and preprocessing
3. Label encoding
4. Train-test splitting
5. Text vectorization using CountVectorizer
6. Model training using Logistic Regression
7. Model evaluation
8. Pipeline creation and model serialization using Joblib

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- CountVectorizer
- Logistic Regression
- Joblib
- Streamlit
- HTML
- CSS

## 📂 Project Structure

```text
MailGuard/
├── app.py
├── train_model.ipynb
├── spam.csv
├── assets/
│   └── style.css
├── templates/
│   ├── header.html
│   └── result.html
├── models/
│   └── spam_model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd MailGuard
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Model Information

The application uses a Logistic Regression classifier with Bag of Words text representation.

The trained model and vectorizer are combined into a Scikit-learn Pipeline and saved using Joblib.

## ⚠️ Disclaimer

MailGuard is an educational machine learning project. Its predictions are estimates and should not be treated as a guarantee that a message is safe or malicious.

## 👩‍💻 Author

Developed as a Machine Learning mini project.
