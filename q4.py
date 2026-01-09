import pandas as pd
import plotly.express as px
import requests, json
data = {
    'State': [
        'Andaman and Nicobar', 'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar',
        'Chandigarh', 'Chhattisgarh', 'Dadra and Nagar Haveli', 'Daman and Diu', 'Delhi',
        'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jammu and Kashmir', 'Jharkhand',
        'Karnataka', 'Kerala', 'Lakshadweep', 'Madhya Pradesh', 'Maharashtra', 'Manipur',
        'Meghalaya', 'Mizoram', 'Nagaland', 'Orissa', 'Puducherry', 'Punjab', 'Rajasthan',
        'Sikkim', 'Tamil Nadu', 'Tripura', 'Uttar Pradesh', 'Uttaranchal', 'West Bengal'
    ],
    'Value': [
        23, 45, 67, 89, 12, 2, 34, 5, 67, 12, 33, 45, 56, 89, 3, 8,
        12, 45, 88, 90, 12, 6, 32, 8, 45, 22, 67, 21, 23, 8, 88, 23, 21, 56, 77
    ]
}
df = pd.DataFrame(data)
url = "https://raw.githubusercontent.com/geohacker/india/master/state/india_telengana.geojson"
geojson_data = requests.get(url).json()
fig = px.choropleth(
    df,
    geojson=geojson_data,
    featureidkey="properties.NAME_1",
    locations="State",
    color="Value",
    color_continuous_scale="Viridis",
    title="Spatial Heatmap of India by State (Scholar No. 2311201179)",
)
fig.update_geos(fitbounds="locations", visible=False)
fig.show()
