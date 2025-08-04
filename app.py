import streamlit as st
from predictor.model import train_model, euro_teams
from predictor.data_loader import load_all_matches
from predictor.feature_engineering import add_basic_features, add_team_form
from predictor.team_logos import get_logo_path
from PIL import Image
import pandas as pd

RESULT_LABELS = {
    "Win": "Home Win",
    "Draw": "Draw",
    "Loss": "Away Win"
}

st.title("⚽ EURO Match Predictor")

# Load and prepare data
df = load_all_matches()
df = add_basic_features(df)
df = add_team_form(df)

# Updated unpacking (added le_result)
model, le_home, le_away, le_tournament, le_result = train_model(df)

teams = sorted(euro_teams)

col1, col2 = st.columns(2)

with col1:
    home = st.selectbox("Home Team", teams, key="home_team")
    logo_path = get_logo_path(home)
    if logo_path:
        st.image(Image.open(logo_path), width=80)
    else:
        st.write("🏳️")

with col2:
    away = st.selectbox("Away Team", teams, key="away_team")
    logo_path_away = get_logo_path(away)
    if logo_path_away:
        st.image(Image.open(logo_path_away), width=80)
    else:
        st.write("🏳️")

def decode_team_ids(df_subset):
    df_copy = df_subset.copy()
    df_copy['home_team'] = le_home.inverse_transform(df_copy['home_team'])
    df_copy['away_team'] = le_away.inverse_transform(df_copy['away_team'])
    df_copy['result'] = le_result.inverse_transform(df_copy['result'])
    return df_copy

if st.button("Predict"):
    home_id = le_home.transform([home])[0]
    away_id = le_away.transform([away])[0]
    tournament = 'euro'
    tournament_id = le_tournament.transform([tournament])[0]

    input_df = pd.DataFrame([{
        'home_team': home_id,
        'away_team': away_id,
        'home_team_form': 0.5,
        'away_team_form': 0.5,
        'tournament': tournament_id
    }])

    probs = model.predict_proba(input_df[['home_team', 'away_team', 'home_team_form', 'away_team_form', 'tournament']])[0]
    labels = le_result.inverse_transform(model.classes_)

    st.subheader("Prediction Probabilities")
    prob_dict = {RESULT_LABELS.get(label, str(label)): prob for label, prob in zip(labels, probs)}

    col_win, col_draw, col_away = st.columns(3)
    col_win.metric("Home Win", f"{prob_dict.get('Home Win', 0)*100:.1f}%")
    col_draw.metric("Draw", f"{prob_dict.get('Draw', 0)*100:.1f}%")
    col_away.metric("Away Win", f"{prob_dict.get('Away Win', 0)*100:.1f}%")

    pred_label = RESULT_LABELS.get(labels[probs.argmax()], str(labels[probs.argmax()]))
    st.success(f"Most likely result: **{pred_label}**")

