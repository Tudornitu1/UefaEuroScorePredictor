from predictor.data_loader import  load_all_matches
from predictor.feature_engineering import add_basic_fetures,add_team_form
from predictor.model import train_model
from predictor.evaluate import evaluate_model

df = load_all_matches()
df = add_basic_fetures(df)
df = add_team_form(df)
model, X_test, y_test = train_model(df)
evaluate_model(model, X_test, y_test)
