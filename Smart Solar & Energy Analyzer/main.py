import pandas as pd
from .data_collector import DataCollector
from .solar_calculator import SolarCalculator
from .outlier_detector import OutlierDetector
from .dashboard import SolarDashboard

class SolarEnergyAnalyzer:
    def __init__(self):
        self.collector = DataCollector()
        self.calculator = SolarCalculator()
        self.detector = OutlierDetector()
        self.dashboard = SolarDashboard()
    
    def analyze_solar_potential(self, location, building_data=None):
        """Analysiert Solarpotenzial für Standort"""
        try:
            # Wetter- und Solardaten sammeln
            weather_data = self.collector.get_weather_data(location)
            solar_data = self.collector.get_solar_data(location)
            
            # Gebäudedaten verarbeiten
            if building_data:
                building_info = self.collector.process_building_data(building_data)
            else:
                building_info = self._get_default_building_data()
            
            # Solarpotenzial berechnen
            potential = self.calculator.calculate_potential(
                location, building_info, weather_data, solar_data
            )
            
            # Ausreißer erkennen
            outliers = self.detector.detect_outliers(weather_data, solar_data)
            
            # Energieeffizienz bewerten
            efficiency = self.calculator.assess_efficiency(building_info, weather_data)
            
            # Dashboard anzeigen
            self.dashboard.display(potential, efficiency, outliers)
            
            return {
                "status": "success",
                "solar_potential": potential,
                "energy_efficiency": efficiency,
                "outliers": outliers
            }
            
        except Exception as e:
            return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    analyzer = SolarEnergyAnalyzer()
    result = analyzer.analyze_solar_potential({"lat": 50.1109, "lon": 8.6821})
    print(result)