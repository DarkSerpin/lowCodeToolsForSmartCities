import pandas as pd
from .gtfs_connector import GTFSConnector
from .weather_integration import WeatherIntegration
from .ml_predictor import MLPredictor
from .dashboard import DelayDashboard

class PublicTransportDelay:
    def __init__(self):
        self.gtfs_connector = GTFSConnector()
        self.weather_integration = WeatherIntegration()
        self.predictor = MLPredictor()
        self.dashboard = DelayDashboard()
    
    def predict_delays(self, line=None, stop=None, date_range=None):
        """Prognostiziert ÖPNV-Verspätungen"""
        try:
            # GTFS-Daten laden
            schedule_data = self.gtfs_connector.load_schedule()
            realtime_data = self.gtfs_connector.load_realtime()
            
            # Wetterdaten integrieren
            weather_data = self.weather_integration.get_weather_for_period(date_range)
            
            # Features für ML vorbereiten
            features = self.predictor.prepare_features(
                schedule_data, realtime_data, weather_data
            )
            
            # Vorhersagen treffen
            predictions = self.predictor.predict(features)
            
            # Hotspots identifizieren
            hotspots = self.predictor.identify_hotspots(predictions)
            
            # Dashboard anzeigen
            self.dashboard.display(predictions, hotspots)
            
            return {
                "status": "success",
                "predictions": predictions,
                "hotspots": hotspots,
                "accuracy_metrics": self.predictor.evaluate_accuracy()
            }
            
        except Exception as e:
            return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    delay_predictor = PublicTransportDelay()
    result = delay_predictor.predict_delays()
    print(result)