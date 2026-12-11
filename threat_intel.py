import sqlite3
import pandas as pd
import networkx as nx

def generate_threat_intel():
    threat_data = [
        {"Address": "1MuleWallet3", "Category": "Ransomware", "Risk_Level": "High"},
        {"Address": "1MuleWallet5", "Category": "Darknet_Market", "Risk_Level": "Critical"},
        {"Address": "1NormalAddr1234", "Category": "Mixer", "Risk_Level": "High"},
        {"Address": "1NormalAddr2345", "Category": "Scam", "Risk_Level": "Medium"}
    ]
    df = pd.DataFrame(threat_data)
    df.to_csv("threat_intel.csv", index=False)
    print("Generated mock threat_intel.csv")

def calculate_risk():
    conn = sqlite3.connect("sombra_ledger.db")
    df_ledger = pd.read_sql_query("SELECT * FROM Transactions", conn)
    conn.close()

    df_intel = pd.read_csv("threat_intel.csv")
    flagged_addresses = df_intel["Address"].tolist()

    G = nx.DiGraph()
    for index, row in df_ledger.iterrows():
        G.add_edge(row["Sender"], row["Receiver"], amount=row["Amount"])

    risk_scores = {}
    for node in G.nodes():
        risk_scores[node] = 0

    for bad_actor in flagged_addresses:
        if bad_actor in G:
            risk_scores[bad_actor] = 100
            for neighbor in G.successors(bad_actor):
                risk_scores[neighbor] = max(risk_scores.get(neighbor, 0), 75)
            for neighbor in G.predecessors(bad_actor):
                risk_scores[neighbor] = max(risk_scores.get(neighbor, 0), 75)

    results = []
    for address, score in risk_scores.items():
        if score > 0:
            category = "Direct Exposure"
            if address in flagged_addresses:
                cat_match = df_intel[df_intel["Address"] == address]["Category"].values[0]
                category = f"Flagged: {cat_match}"
            elif score == 75:
                category = "Indirect Exposure (1-Hop)"
                
            results.append({
                "Wallet_Address": address,
                "Risk_Score": score,
                "Exposure_Type": category
            })

    df_results = pd.DataFrame(results).sort_values(by="Risk_Score", ascending=False)
    
    print("\n--- THREAT INTELLIGENCE RISK REPORT ---")
    print(df_results.to_string(index=False))
    
    df_results.to_csv("wallet_risk_report.csv", index=False)
    print("\nSaved to 'wallet_risk_report.csv'")

if __name__ == "__main__":
    generate_threat_intel()
    calculate_risk()