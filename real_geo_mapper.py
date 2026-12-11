import pandas as pd
import sqlite3
import networkx as nx
import folium

def run_dynamic_mapping():
    df_geo = pd.read_csv("geo_lookup.csv")
    geo_dict = df_geo.set_index("Address").to_dict(orient="index")

    conn = sqlite3.connect("sombra_ledger.db")
    df_txns = pd.read_sql_query("SELECT * FROM Transactions", conn)
    conn.close()

    G = nx.DiGraph()
    for _, row in df_txns.iterrows():
        G.add_edge(row["Sender"], row["Receiver"], amount=row["Amount"])

    victim_node = "Victim_Exchange"
    lengths = nx.single_source_shortest_path_length(G, victim_node)
    final_node = max(lengths, key=lengths.get)
    dynamic_path = nx.shortest_path(G, source=victim_node, target=final_node)

    m = folium.Map(location=[20, 0], zoom_start=2, tiles="OpenStreetMap")
    
    coords_list = []

    for i, wallet in enumerate(dynamic_path):
        if wallet in geo_dict:
            info = geo_dict[wallet]
            coords = [info["Lat"], info["Lon"]]
            coords_list.append(coords)
            
            color = "red" if info["Risk"] == "High" else ("orange" if info["Risk"] == "Medium" else "green")
            
            folium.Marker(
                location=coords,
                popup=f"<b>Wallet:</b> {wallet}<br><b>Jurisdiction:</b> {info['Country']}<br><b>Risk:</b> {info['Risk']}",
                icon=folium.Icon(color=color, icon="info-sign")
            ).add_to(m)
            
            folium.Marker(
                location=coords,
                icon=folium.DivIcon(html=f"""<div style="font-size: 12pt; color: white; font-weight: bold; text-shadow: 1px 1px 2px black;">Hop {i+1}</div>""")
            ).add_to(m)

    if len(coords_list) > 1:
        folium.PolyLine(coords_list, color="red", weight=3, opacity=0.8, dash_array='10').add_to(m)
        
    m.save("sombra_dynamic_map.html")

if __name__ == "__main__":
    run_dynamic_mapping()