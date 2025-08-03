from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


euro_teams = [
    "Albania", "Andorra", "Armenia", "Austria", "Azerbaijan", "Belarus", "Belgium", "Bosnia and Herzegovina",
    "Bulgaria", "Croatia", "Cyprus", "Czech Republic", "Denmark", "England", "Estonia", "Faroe Islands",
    "Finland", "France", "Georgia", "Germany", "Gibraltar", "Greece", "Hungary", "Iceland", "Ireland",
    "Israel", "Italy", "Kazakhstan", "Kosovo", "Latvia", "Liechtenstein", "Lithuania", "Luxembourg",
    "Malta", "Moldova", "Montenegro", "Netherlands", "North Macedonia", "Northern Ireland", "Norway",
    "Poland", "Portugal", "Republic of Ireland", "Romania", "Russia", "San Marino", "Scotland", "Serbia",
    "Slovakia", "Slovenia", "Spain", "Sweden", "Switzerland", "Turkey", "Ukraine", "Wales"
]



def train_model(df):
    features = ['home_team', 'away_team', 'home_team_form', 'away_team_form', 'tournament']
    df = df[df['home_team'].isin(euro_teams) & df['away_team'].isin(euro_teams)]

    le_home = LabelEncoder()
    le_away = LabelEncoder()
    le_tournament = LabelEncoder()

    df['home_team_enc'] = le_home.fit_transform(df['home_team'])
    df['away_team_enc'] = le_away.fit_transform(df['away_team'])
    df['tournament_enc'] = le_tournament.fit_transform(df['tournament'])

    X = df[['home_team_enc', 'away_team_enc', 'home_team_form', 'away_team_form', 'tournament_enc']]
    y = df['result']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    clf = RandomForestClassifier()
    clf.fit(X_train, y_train)

    return clf, le_home, le_away, le_tournament, X_test, y_test
