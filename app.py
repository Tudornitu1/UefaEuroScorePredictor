import streamlit as st
from predictor.model import train_model
from predictor.data_loader import load_all_matches
from predictor.feature_engineering import add_basic_features, add_team_form
from predictor.team_logos import get_logo_path
from PIL import Image
euro_teams = [
    "Albania", "Austria", "Azerbaijan", "Belarus", "Belgium", "Bosnia and Herzegovina",
    "Bulgaria", "Croatia", "Cyprus", "Czech Republic", "Denmark", "England", "Estonia", "Faroe Islands",
    "Finland", "France", "Georgia", "Germany", "Gibraltar", "Greece", "Hungary", "Iceland", "Ireland",
    "Israel", "Italy", "Kazakhstan", "Kosovo", "Latvia", "Liechtenstein", "Lithuania", "Luxembourg",
    "Malta", "Moldova", "Montenegro", "Netherlands", "North Macedonia", "Northern Ireland", "Norway",
    "Poland", "Portugal", "Republic of Ireland", "Romania", "Russia", "San Marino", "Scotland", "Serbia",
    "Slovakia", "Slovenia", "Spain", "Sweden", "Switzerland", "Turkey", "Ukraine", "Wales"
]


st.title("EURO Match Predictor")

df = load_all_matches()
df = add_basic_features(df)
df = add_team_form(df)
model, le_home, le_away, le_tournament, X_test, y_test = train_model(df)

# Get team names for dropdown from encoder classes
teams = sorted(euro_teams)

home = st.selectbox("Home Team", teams, key="home_team")
away = st.selectbox("Away Team", teams, key="away_team")

logo_path = get_logo_path(home)
if logo_path:
    st.image(Image.open(logo_path), width=60)
else:
    st.text("Logo not found")

logo_path = get_logo_path(away)
if logo_path:
    st.image(Image.open(logo_path), width=60)
else:
    st.text("Logo not found")

if st.button("Predict"):
    home_id = le_home.transform([home])[0]
    away_id = le_away.transform([away])[0]
    tournament_id = le_tournament.transform([0])[0]  # 0 for EURO or adjust accordingly

    input_df = df.iloc[0:1].copy()
    input_df['home_team_enc'] = home_id
    input_df['away_team_enc'] = away_id
    input_df['home_team_form'] = 0.5
    input_df['away_team_form'] = 0.5
    input_df['tournament_enc'] = tournament_id

    features = ['home_team_enc', 'away_team_enc', 'home_team_form', 'away_team_form', 'tournament_enc']
    pred = model.predict(input_df[features])
    st.success(f"Predicted Result: **{pred[0]}**")
