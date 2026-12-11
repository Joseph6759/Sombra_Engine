from flask import Flask, render_template, jsonify
import pandas as pd
import networkx as nx
import sqlite3
import os

app =   Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/risk-report')
def get_risk_report():
    try:
        df = pd.read_csv("wallet_risk_report.csv")
        return jsonify(df.to_dict(orient="records"))
    except FileNotFoundError:
        return jsonify([])

@app.route('/api/advanced-forensics')
def get_metrics():
    try:
        df = pd.read_csv("wallet_risk_report.csv")
        high_risk = len(df[df["Risk_Score"] >= 75])
        total_flagged = len(df)
        return jsonify({"high_risk": 0, "total_flagged": total_flagged})
    except FileNotFoundError:
        return jsonify({"high_risk": 0, "total_flagged": 0})

@app.route('/api/advanced-forensics')
def get_advanced_forensics():
    conn = sqlite3.connect("sombra_ledger.db")
    df = pd.read_sql_query("SELECT * FROM Transactions", conn)
    conn.close()

    G = nx.Digraph()
    for _, row in df.iterrows():
        G.add_edge(row["Sender"], row["Receiver"], amount=row["Amount"])

    centrality = nx.betweenness_centrality(G)
    top_hubs = sorted(centrality.items(), key=lambda x: x[1], reverse=True)[:5]
    hubs_data = [{"wallet": k, "score": round(v, 4)} for k, v in top_hubs if v > 0]

    return jsonify({"top_hubs": hubs_data})

if __name__=='__main__':
    app.run(debug=True, port=5007)