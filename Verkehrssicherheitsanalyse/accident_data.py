import pandas as pd
import requests

class AccidentData:
    def __init__(self):
        self.unfallatlas_url = "https://www.opengeodata.nrw.de/produkte/transport_verkehr/unfallatlas/"
    
    def load_data(self, region=None, time_range=None):
        """Lädt Unfalldaten vom Unfallatlas"""
        try:
            # Mockup-Daten für Demonstration
            return self._generate_mock_accident_data()
            
        except Exception as e:
            print(f"Fehler beim Laden der Unfalldaten: {e}")
            return pd.DataFrame()
    
    def _generate_mock_accident_data(self):
        """Generiert Mockup-Unfalldaten"""
        dates = pd.date_range('2020-01-01', '2024-12-31', freq='D')
        accident_types = ['Schwer', 'Leicht', 'Mit Todesfolge']
        participant_types = ['Auto', 'Fahrrad', 'Fußgänger', 'Motorrad']
        
        data = []
        for date in dates[:1000]:  # Begrenzt für Demo
            data.append({
                'date': date,
                'latitude': 50.11 + np.random.uniform(-0.1, 0.1),
                'longitude': 8.68 + np.random.uniform(-0.1, 0.1),
                'accident_type': np.random.choice(accident_types),
                'participants': np.random.choice(participant_types, 2).tolist(),
                'severity': np.random.randint(1, 4),
                'weather_conditions': np.random.choice(['trocken', 'nass', 'nebel'])
            })
        
        return pd.DataFrame(data)