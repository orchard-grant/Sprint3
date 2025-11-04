import geopandas as gpd
import folium
import matplotlib.pyplot as plt

url = "https://naturalearth.s3.amazonaws.com/110m_cultural/ne_110m_admin_0_countries.zip"
world = gpd.read_file(url)

world.plot()
plt.title("Hello World GIS Map")
plt.show()

m = folium.Map(location=[20,0], zoom_start=2)
folium.GeoJson(world).add_to(m)
m.save("world_map.html")

print("Good job, there's your map")