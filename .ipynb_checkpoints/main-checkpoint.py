from predictor.data_loader import load_euro_matches
from predictor.feature_engineering import add_basic_fetures
from predictor.model import train_model
from predictor.evaluate import evaluate_model

df = load_euro_matches()
df = add_basic_fetures(df)
model, X_test, y_test = train_model(df)
evaluate_model(model, X_test, y_test)
