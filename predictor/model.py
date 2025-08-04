from sklearn.preprocessing import LabelEncoder
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split



euro_teams = [
    "Albania", "Andorra", "Armenia", "Austria", "Azerbaijan", "Belarus", "Belgium", "Bosnia and Herzegovina",
    "Bulgaria", "Croatia", "Cyprus", "Czech Republic", "Denmark", "England", "Estonia", "Faroe Islands",
    "Finland", "France", "Georgia", "Germany", "Gibraltar", "Greece", "Hungary", "Iceland", "Ireland",
    "Israel", "Italy", "Kazakhstan", "Kosovo", "Latvia", "Liechtenstein", "Lithuania", "Luxembourg",
    "Malta", "Moldova", "Montenegro", "Netherlands", "North Macedonia", "Northern Ireland", "Norway",
    "Poland", "Portugal", "Republic of Ireland", "Romania", "Russia", "San Marino", "Scotland", "Serbia",
    "Slovakia", "Slovenia", "Spain", "Sweden", "Switzerland", "Turkey", "Ukraine", "Wales"
]

def normalize_tournaments(df):
    df['tournament'] = df['tournament'].str.lower().str.strip()
    mapping = {
        'uefa euro': 'euro',
        'european championship': 'euro',
        'friendlies': 'friendly',
        'friendly': 'friendly',
        'uefa nations league': 'nations league',
        'nations league': 'nations league',
        'qualifier': 'qualifying',
        'qualification': 'qualifying',
        'qualifying': 'qualifying',
    }
    df['tournament'] = df['tournament'].replace(mapping)
    return df

def train_model(df):
    df = df[df['home_team'].isin(euro_teams) & df['away_team'].isin(euro_teams)]
    df = normalize_tournaments(df)
    tournament_list = df['tournament'].unique().tolist()

    le_home = LabelEncoder()
    le_away = LabelEncoder()
    le_tournament = LabelEncoder()
    le_result = LabelEncoder()  # NEW

    le_home.fit(euro_teams)
    le_away.fit(euro_teams)
    le_tournament.fit(tournament_list)
    le_result.fit(df['result'])  # Fit the result encoder on actual data

    df = df.copy()
    df['home_team'] = le_home.transform(df['home_team'])
    df['away_team'] = le_away.transform(df['away_team'])
    df['tournament'] = le_tournament.transform(df['tournament'])
    df['result'] = le_result.transform(df['result'])  # Encode result

    features = ['home_team', 'away_team', 'home_team_form', 'away_team_form', 'tournament']
    X = df[features]
    y = df['result']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = XGBClassifier(use_label_encoder=False, eval_metric='mlogloss')
    model.fit(X_train, y_train)

    return model, le_home, le_away, le_tournament, le_result
