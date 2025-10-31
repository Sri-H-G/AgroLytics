import ssl
import certifi
import ee
import geemap
import numpy as np

# Ensure SSL works inside .venv
ssl._create_default_https_context = lambda: ssl.create_default_context(cafile=certifi.where())

# Authenticate Earth Engine
ee.Authenticate()  
ee.Initialize(project='agrolytics-research')
print("Earth Engine connected!")

#Load the Dataset
dataset = ee.ImageCollection("GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL")

point = ee.Geometry.Point([-121.8036, 39.0372])

image_2023 = dataset.filterDate('2023-01-01', '2024-01-01').filterBounds(point).first()
image_2024 = dataset.filterDate('2024-01-01', '2025-01-01').filterBounds(point).first()

#Visualize 3 Embedding 
vis_params = {
    'bands': ['A01', 'A02', 'A09'], 
    'min': -0.3, 
    'max': 0.3
}

#Create map 
Map = geemap.Map()
Map.addLayer(image_2023, vis_params, '2023 embeddings')
Map.addLayer(image_2024, vis_params, '2024 embeddings')

Map.centerObject(point, 12)
Map

#Dot product the embeddings 
similarity = image_2023.multiply(image_2024).reduce(ee.Reducer.sum())

Map.addLayer(similarity, {
    'min': 0,
    'max': 1,
    'palette': ['white', 'black']},'Similarity')
Map 
Map.to_html('map.html')