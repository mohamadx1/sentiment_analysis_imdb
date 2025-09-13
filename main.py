import pandas as pd
from sklearn.model_selection import train_test_split
from src.data_preprocessing import clean_text
from src.feature_engineering import get_tfidf_features
from src.models import train_logistic_regression, train_naive_bayes, evaluate_model

# Load data
df = pd.read_csv("data/IMDB_Dataset.csv")
df['review'] = df['review'].apply(clean_text)

# Encode labels
df['sentiment'] = df['sentiment'].map({'positive': 1, 'negative': 0})

# Split data
X_train, X_test, y_train, y_test = train_test_split(df['review'], df['sentiment'], test_size=0.2, random_state=42)

# Features
X_train_vec, X_test_vec, vectorizer = get_tfidf_features(X_train, X_test)

# Logistic Regression
log_model = train_logistic_regression(X_train_vec, y_train)
acc, cm = evaluate_model(log_model, X_test_vec, y_test)
print("Logistic Regression Accuracy:", acc)
print("Confusion Matrix:\n", cm)

# Naive Bayes
nb_model = train_naive_bayes(X_train_vec, y_train)
acc, cm = evaluate_model(nb_model, X_test_vec, y_test)
print("Naive Bayes Accuracy:", acc)
print("Confusion Matrix:\n", cm)
