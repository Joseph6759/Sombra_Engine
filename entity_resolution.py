import sqlite3
import pandas as pd

def tag_wallets():
    print("--- [ENTITY RESOLUTION] TAGGING WALLET ---")

    conn = sqlite3.connect("sombra_ledger.db")
    df_txns = pd.read_sql_query("SELECT * FROM Transactions", conn)
    conn.close()

    try:
        df_intel = pd.read_csv("threat_intel.csv")
    except FileNotFoundError:
        print("Error: threat_intel.csv not found.")
        return

    entity_map = {}
    for index, row in df_intel.iterrows():
        entity_map[row["Address"]] = row["Category"]

    entity_map["1HackerWallet"] = "Hacker Master Wallet"
    entity_map["Victim_Exchange"] = "Victim_Exchange"

    for i in range(1, 6):
        entity_map[f"1MuleWallet{i}"] = f"Mule Layer {i}"

        df_txns["Sender_Entity"] = df_txns["Sender"].map(entity_map).fillna(df_txns["Sender"])
        df_txns["Receiver_Entity"] = df_txns["Receiver"].map(entity_map).fillna(df_txns["Receiver"])

        print("\n--- TAGGED TRANSACTIONS (Sample) ---")
        print(df_txns[["Sender_Entity", "Receiver_Entity", "Amount"]].head(10).to_string(index=False))

        conn = sqlite3.connect("sombra_ledger.db")
        df_txns.to_sql("Tagged_Transactions", conn, if_exists="replace", index=False)
        conn.close()

        print("\nSuccess! Entity tag saved to 'Tagged_Transactions' table in database.")

if __name__=="__main__":
    tag_wallets()

    