import pandas as pd

def generate_geo_lookup():
    data = [
        {"Address": "Victim_Exchage", "Country":"USA", "Lat":37.0902, "Lon": -95.7129, "Risk":"Low"},
        {"Address": "1HackerWallet", "Country":"Russia", "Lat":61.5240, "Lon": 105.3188, "Risk":"High"},
        {"Address": "1MuleWallet1", "Country":"UAE", "Lat":23.4241, "Lon": 53.8478, "Risk":"Medium"},
        {"Address": "1MuleWallet2", "Country":"Hong Kong", "Lat":22.3193, "Lon":114.1694, "Risk":"Medium"},
        {"Address": "1MuleWallet3", "Country":"Singapore", "Lat":1.3521, "Lon":103.8198, "Risk":"Low"},
        {"Address": "1MuleWallet4", "Country":"Japan", "Lat":36.2048, "Lon":138.2529, "Risk":"Low"},
        {"Address": "1MuleWallet5", "Country":"Switzerland", "Lat":46.8182, "Lon":8.2275, "Risk":"Low"},
    ]
    df = pd.DataFrame(data)
    df.to_csv("geo_lookup.csv", index=False)
    print("Success! Created 'geo_look.csv' reference database.")

if __name__=="__main__":
    generate_geo_lookup()