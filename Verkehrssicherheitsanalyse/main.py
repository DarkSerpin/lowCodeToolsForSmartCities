import geopandas as gpd
from .accident_data import AccidentData
from .osm_connector import OSMConnector
from .weather_connector import WeatherConnector
from .analyzer import SafetyAnalyzer
from .dashboard import SafetyDashboard

class TrafficSafetyAnalysis:
    def __init__(self):
        self.accident_data = AccidentData()
        self.osm_connector = OSMConnector()
        self.weather_connector = WeatherConnector()
        self.analyzer = SafetyAnalyzer()
        self.dashboard = SafetyDashboard()
    
    def analyze_safety(self, region=None, time_range=None, filters=None):
        """Hauptfunktion für Verkehrssicherheitsanalyse"""
        try:
            # Unfalldaten laden
            accidents = self.accident_data.load_data(region, time_range)
            
            # OSM-Daten für Infrastruktur
            infrastructure = self.osm_connector.get_infrastructure(region)
            
            # Wetterdaten integrieren
            weather_data = self.weather_connector.get_weather_data(time_range)
            
            # Analyse durchführen
            analysis_results = self.analyzer.analyze(
                accidents, infrastructure, weather_data, filters
            )
            
            # Dashboard anzeigen
            self.dashboard.display(analysis_results)
            
            return {
                "status": "success",
                "hotspots": analysis_results.hotspots,
                "statistics": analysis_results.statistics,
                "vulnerable_analysis": analysis_results.vulnerable_users
            }
            
        except Exception as e:
            return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    safety_analysis = TrafficSafetyAnalysis()
    result = safety_analysis.analyze_safety()
    print(result)