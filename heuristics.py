import sqlite3
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

def load_data():
    conn = sqlite3.connect("sombra_ledger.db")
    df = pd.read_sql_query("SELECT * FROM Transactions", conn)
    conn.close()
    return df

def detect_common_input_clusters(df):
    print("\n--- [HEURISTIC 1] COMMON INPUT OWNERSHIP CLUSTERING ---")
    G_cluster = nx.Graph()

    for index, row in df.iterrows():
        inputs = str(row["Inputs"]).split(",")
        if len(inputs) > 1:
            clean_inputs = [i.strip() for i in inputs]
            for i in range(len(clean_inputs)):
                for j in range(i + 1, len(clean_inputs)):
                    G_cluster.add_edge(clean_inputs[i], clean_inputs[j])

    clusters = list(nx.connected_components(G_cluster))
    
    if clusters:
        for idx, cluster in enumerate(clusters):
            print(f"Cluster {idx + 1} Detected: {list(cluster)}")
            print("Conclusion: These wallets are controlled by the SAME entity.")
    else:
        print("No multi-input transactions found.")

def trace_peel_chain(df):
    print("\n--- [HEURISTIC 2] AUTOMATED PEEL CHAIN TRACER ---")
    
    G = nx.DiGraph()
    for index, row in df.iterrows():
        G.add_edge(row["Sender"], row["Receiver"], amount=row["Amount"], txid=row["TxID"])

    victim_txs = df[df["Sender"] == "Victim_Exchange"]
    if victim_txs.empty:
        print("Victim transaction not found.")
        return None, None
        
    hacker_wallet = victim_txs.iloc[0]["Receiver"]
    current_amount = victim_txs.iloc[0]["Amount"]
    
    print(f"Initial Hack Detected: Victim_Exchange -> {hacker_wallet} ({current_amount} BTC)")
    print("Tracing peel chain...")
    
    path = [hacker_wallet]
    current_node = hacker_wallet
    
    for _ in range(10):
        if current_node in G:
            out_edges = list(G.out_edges(current_node, data=True))
            
            if out_edges:
                next_edge = max(out_edges, key=lambda x: x[2]['amount'])
                next_node = next_edge[1]
                amount = next_edge[2]['amount']
                
                print(f"  -> Hop: {current_node} sends {amount} BTC to {next_node}")
                path.append(next_node)
                current_node = next_node
            else:
                print(f"  FINAL CASH-OUT DESTINATION: {current_node}")
                break
                
    return path, G

def visualize_peel_chain(path, G):
    print("\nGenerating Forensic Graph...")
    subgraph = G.subgraph(path)
    
    plt.figure(figsize=(12, 6), facecolor='#0f172a')
    ax = plt.gca()
    ax.set_facecolor('#0f172a')
    
    pos = nx.spring_layout(subgraph, seed=42)
    
    node_colors = []
    for node in subgraph.nodes():
        if node == "Victim_Exchange": node_colors.append("#ef4444")
        elif "Mule" in node: node_colors.append("#f59e0b")
        else: node_colors.append("#38bdf8")
        
    nx.draw_networkx_nodes(subgraph, pos, node_size=2000, node_color=node_colors, edgecolors="white")
    nx.draw_networkx_edges(subgraph, pos, width=2, arrowsize=20, edge_color="#475569")
    nx.draw_networkx_labels(subgraph, pos, font_size=9, font_color="white", font_weight="bold")
    
    plt.title("Blockchain Forensics: Peel Chain Tracing", color="white", fontsize=16, fontweight="bold")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig("forensic_peel_chain.png", dpi=300, facecolor='#0f172a')
    print("Success! Graph saved as 'forensic_peel_chain.png'")
    plt.show()

if __name__ == "__main__":
    df = load_data()
    detect_common_input_clusters(df)
    path, G = trace_peel_chain(df)
    if path:
        visualize_peel_chain(path, G)