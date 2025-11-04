import folium
import geopandas as gpd
from folium.plugins import LocateControl
from folium import Element

trails = gpd.read_file("data/export.geojson")

trails = trails.to_crs(epsg=3857)
trails["length_miles"] = trails.geometry.length / 1609.34
trails = trails.to_crs(epsg=4326)

m = folium.Map(location=[43.75, -111.05], zoom_start=11, tiles="OpenStreetMap")

for _, row in trails.iterrows():
    name = row.get("name", "Unnamed Trail")
    length = round(row.get("length_miles", 0), 2)
    tooltip_text = f"<b>{name}</b><br>Length: {length} miles"

    folium.GeoJson(
        row["geometry"],
        tooltip=tooltip_text,
        style_function=lambda x: {"color": "blue", "weight": 3},
    ).add_to(m)

title_html = '''
     <h3 align="center" style="font-size:20px"><b>Teton Canyon Trail Map</b></h3>
     '''
m.get_root().html.add_child(Element(title_html))

LocateControl(auto_start=False).add_to(m)

m.save("simple_trails_map.html")
print("Map saved!")
