import pandas as pd
import requests
from .eview_connector import EViewConnector
from .data_processor import DataProcessor
from .dashboard import ResourceDashboard

class ResourceMonitoring:
    def __init__(self):
        self.connector = EViewConnector()
        self.processor = DataProcessor()
        self.dashboard = ResourceDashboard()
        
    def run_analysis(self, building_types=None, aggregation_level="daily"):
        """Hauptfunktion für Ressourcenmonitoring"""
        try:
            # Daten von eView API abrufen
            raw_data = self.connector.fetch_data(building_types)
            
            # Daten verarbeiten und aggregieren
            processed_data = self.processor.aggregate_data(
                raw_data, aggregation_level
            )
            
            # Statistische Analysen durchführen
            statistics = self.processor.calculate_statistics(processed_data)
            
            # Dashboard anzeigen
            self.dashboard.display(processed_data, statistics)
            
            return {
                "status": "success",
                "data": processed_data,
                "statistics": statistics
            }
            
        except Exception as e:
            return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    monitor = ResourceMonitoring()
    result = monitor.run_analysis()
    print(result)