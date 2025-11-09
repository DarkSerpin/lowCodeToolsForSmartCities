import pandas as pd
from .data_aggregator import DataAggregator
from .risk_assessment import RiskAssessment
from .recommendation_engine import RecommendationEngine
from .dashboard import HealthDashboard

class HealthDashboardSystem:
    def __init__(self):
        self.aggregator = DataAggregator()
        self.risk_assessment = RiskAssessment()
        self.recommendation_engine = RecommendationEngine()
        self.dashboard = HealthDashboard()
    
    def generate_recommendations(self, user_profile, location):
        """Generiert personalisierte Gesundheitsempfehlungen"""
        try:
            # Umweltdaten aggregieren
            air_quality = self.aggregator.get_air_quality(location)
            pollen_data = self.aggregator.get_pollen_data(location)
            uv_data = self.aggregator.get_uv_index(location)
            weather_data = self.aggregator.get_weather_data(location)
            
            # Risikobewertung durchführen
            risk_score = self.risk_assessment.calculate_risk(
                user_profile, air_quality, pollen_data, uv_data, weather_data
            )
            
            # Personalisierte Empfehlungen generieren
            recommendations = self.recommendation_engine.generate_recommendations(
                user_profile, risk_score, air_quality, pollen_data, uv_data, weather_data
            )
            
            # Vorhersagen erstellen
            forecasts = self.aggregator.get_3day_forecast(location)
            
            # Dashboard anzeigen
            self.dashboard.display(
                user_profile, risk_score, recommendations, forecasts
            )
            
            return {
                "status": "success",
                "risk_score": risk_score,
                "recommendations": recommendations,
                "forecasts": forecasts
            }
            
        except Exception as e:
            return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    health_system = HealthDashboardSystem()
    
    # Beispiel-Profil
    sample_profile = {
        "age": 35,
        "has_asthma": True,
        "pollen_allergies": ["Birke", "Gräser"],
        "sensitivity_level": "medium"
    }
    
    result = health_system.generate_recommendations(
        sample_profile, {"lat": 50.1109, "lon": 8.6821}
    )
    print(result)