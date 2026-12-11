import sqlite3
import pandas as pd
import networkx as nx

def run_advanced_forensics():
    conn = sqlite3.connect("sombra_ledger.db")
    df = pd.read_sql_query("SELECT * FROM Transactions", conn)
    conn.close()

    G = nx.DiGraph()
    for index, row in df.iterrows():
        G.add_edge(row["Sender"], row["Receiver"], amount=row["Amount"])

    print("--- [1/2] GRAPH CENTRALITY (IDENTIFYING THE MASTERMIND) ---")
    if len(G) > 0:
        centrality = nx.betweenness_centrality(G)
        sorted_centrality = sorted(centrality.items(), key=lambda item: item[1], reverse=True)
        
        print("Top 5 Most Important Wallets in the Network:")
        for wallet, score in sorted_centrality[:5]:
            if score > 0:
                print(f"  Wallet: {wallet} | Centrality Score: {score:.4f}")

    print("\n--- [2/2] TAINT ANALYSIS (CONTAMINATION SCORE) ---")
    try:
        df_intel = pd.read_csv("threat_intel.csv")
        bad_wallets = df_intel["Address"].tolist()
    except FileNotFoundError:
        print("Threat intel file not found. Run step3 first.")
        return

    taint_scores = {node: 0.0 for node in G.nodes()}

    for bad_wallet in bad_wallets:
        if bad_wallet in G:
            taint_scores[bad_wallet] = 100.0
            
            for successor in G.successors(bad_wallet):
                edge_data = G.get_edge_data(bad_wallet, successor)
                amount = edge_data.get("amount", 0)
                
                if amount > 10:
                    taint_scores[successor] = min(taint_scores[successor] + 50.0, 100.0)
                else:
                    taint_scores[successor] = min(taint_scores[successor] + 20.0, 100.0)

    tainted_wallets = {k: v for k, v in taint_scores.items() if v > 0}
    sorted_taint = sorted(tainted_wallets.items(), key=lambda item: item[1], reverse=True)

    print("Tainted Wallets (Contaminated by Illicit Funds):")
    for wallet, score in sorted_taint:
        if score > 0:
            print(f"  Wallet: {wallet} | Taint Score: {score:.1f}%")

if __name__ == "__main__":
    run_advanced_forensics()