def add_basic_features(df):
    df['goal_diff'] = df['home_score'] - df['away_score']

    def get_result(row):
        if row['goal_diff'] > 0:
            return 'Win'
        elif row['goal_diff'] < 0:
            return 'Loss'
        else:
            return 'Draw'

    df['result'] = df.apply(get_result, axis=1)
    return df

def add_team_form(df, window=5):
    df = df.sort_values('date')
    df['home_team_form'] = 0.5
    df['away_team_form'] = 0.5
    df['home_team_form'] = df['home_team_form'].astype(float)
    df['away_team_form'] = df['away_team_form'].astype(float)

    team_results = {}

    for i, row in df.iterrows():
        home = row['home_team']
        away = row['away_team']

        home_form = team_results.get(home, [])[-window:]
        away_form = team_results.get(away, [])[-window:]

        df.at[i, 'home_team_form'] = sum(home_form) / window if home_form else 0.5
        df.at[i, 'away_team_form'] = sum(away_form) / window if away_form else 0.5

        if row['result'] == 'Win':
            team_results.setdefault(home, []).append(1)
            team_results.setdefault(away, []).append(0)
        elif row['result'] == 'Loss':
            team_results.setdefault(home, []).append(0)
            team_results.setdefault(away, []).append(1)
        else:
            team_results.setdefault(home, []).append(0.5)
            team_results.setdefault(away, []).append(0.5)

    return df
