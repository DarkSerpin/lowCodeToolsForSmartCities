import matplotlib.pyplot as plt
import seaborn as sns
import folium

class Visualization:
    """Basis-Klasse für Visualisierungen"""
    
    def __init__(self):
        plt.style.use('seaborn-v0_8')
    
    def create_map(self, center_lat, center_lon, zoom_start=12):
        """Erstellt eine Basis-Karte"""
        return folium.Map(
            location=[center_lat, center_lon],
            zoom_start=zoom_start,
            tiles='OpenStreetMap'
        )
    
    def create_heatmap(self, data, lat_col, lon_col, weight_col=None):
        """Erstellt eine Heatmap"""
        base_map = self.create_map(
            data[lat_col].mean(),
            data[lon_col].mean()
        )
        
        if weight_col:
            heat_data = [[row[lat_col], row[lon_col], row[weight_col]] 
                        for _, row in data.iterrows()]
        else:
            heat_data = [[row[lat_col], row[lon_col], 1] 
                        for _, row in data.iterrows()]
        
        from folium.plugins import HeatMap
        HeatMap(heat_data).add_to(base_map)
        
        return base_map