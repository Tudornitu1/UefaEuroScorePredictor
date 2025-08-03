import pandas as pd
import os

def load_euro_matches(path="archive/matches/matches/euro/2024.csv"):
    df=pd.read_csv(path)
    return df

def load_all_matches():
    euro = pd.read_csv('archive/matches/matches/euro/2024.csv')
    qualifiers = pd.read_csv('archive/matches/matches/qualifying_1960-2024.csv')
    nations = pd.concat([pd.read_csv(f'archive/matches/matches/nations/{year}.csv') for year in [2019, 2021, 2023, 2025]])
    friendlies = pd.read_csv('archive/matches/matches/friendly_2021-2025.csv')

    euro['tournament'] = 'EURO'
    qualifiers['tournament'] = 'Qualifier'
    nations['tournament'] = 'Nations League'
    friendlies['tournament'] = 'Friendly'

    return pd.concat([euro, qualifiers, nations, friendlies])
