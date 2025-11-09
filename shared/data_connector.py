import requests
import pandas as pd

class DataConnector:
    """Basis-Klasse für Datenverbindungen"""
    
    def __init__(self):
        self.session = requests.Session()
    
    def api_call(self, url, params=None, headers=None):
        """Generischer API-Aufruf"""
        try:
            response = self.session.get(
                url, 
                params=params, 
                headers=headers,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API-Fehler: {e}")
            return None
    
    def csv_to_dataframe(self, csv_url):
        """Lädt CSV-Daten in DataFrame"""
        try:
            return pd.read_csv(csv_url)
        except Exception as e:
            print(f"CSV-Ladefehler: {e}")
            return pd.DataFrame()