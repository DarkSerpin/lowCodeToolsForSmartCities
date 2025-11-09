import requests
import pandas as pd

class EViewConnector:
    def __init__(self):
        self.base_url = "https://www.eview.de/e1/OpenDataSTMS.php"
        
    def fetch_data(self, building_types=None):
        """Daten von eView API abrufen"""
        default_types = [
            "Verwaltungseinrichtungen",
            "Schulen", 
            "Kindertagesstätten",
            "Sportanlagen",
            "Gesundheitswesen",
            "Freizeitgestaltung"
        ]
        
        building_types = building_types or default_types
        
        try:
            # Mockup: Simuliert API-Aufruf
            mock_data = self._generate_mock_data(building_types)
            return mock_data
            
        except Exception as e:
            print(f"Fehler beim Datenabruf: {e}")
            return pd.DataFrame()
    
    def _generate_mock_data(self, building_types):
        """Generiert Mockup-Daten für Demonstration"""
        dates = pd.date_range('2024-01-01', '2024-12-31', freq='H')
        data = []
        
        for building_type in building_types:
            for date in dates:
                data.append({
                    'timestamp': date,
                    'building_type': building_type,
                    'energy_consumption_kwh': np.random.normal(100, 20),
                    'water_consumption_l': np.random.normal(500, 100),
                    'heat_consumption_kwh': np.random.normal(80, 15)
                })
        
        return pd.DataFrame(data)