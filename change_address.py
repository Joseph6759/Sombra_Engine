import pandas as pd
import networkx as nx
import random

def run_change_address_detection():
    print("--[HEURISTIC 3] CHANGE ADDRESS DETECTION ---")


    transaction_data = [
        {"TxID":"TX-999", "Input_Address": "1Hackerwallet", "Output_Address": "1EchangeDeposit", "Amount":10.0},
        {"TxID":"TX-999", "Input_Address": "1Hackerwallet", "Output_Address": "1ChangeAddress_A", "Amount":89.0}
    ]

    df = pd.DataFrame(transaction_data)

    print(f"Analyzing Transaction: {df.iloc[0]['TxID']}")
    print(f"Input: {df.iloc[0]['Input_Address']}")

    outputs = df[df["TxID"] == "TX-999"]

    print("\nOutput found:")
    for index, row in outputs.iterrows():
        print(f" -> Wallet: {row['Output_Address']} | Amount: {row['Amount']} BTC")

    print("\n[AI ANALYSIS] Applying Changr Address Heuristic...")

    sorted_outputs = outputs.sort_values(by="Amount", ascending=False)
    change_address = sorted_outputs.iloc[0]["Output_Address"]
    payment_address = sorted_outputs.iloc[1]["Output_Address"]

    print(f" 🏆 Highest amount ({sorted_outputs.iloc[0]['Amount']} BTC) -> Likely CHANGE ADDRESS: {change_address}")
    print(f" 💸 Lower amount ({sorted_outputs.iloc[1]['Amount']} BTC) -> Likely PAYMENT: {payment_address}")

    G = nx.DiGraph()
    G.add_edge("1HackerWallet", "1ExchangeDeposit", amount=10.0, label="Payment")
    G.add_edge("1HackerWallet", "1ChangeAddress_A", amount=89.0, label="Change")

    print("\nConclusion: The hacker still controls 89.0 BTC in wallet '1ChangeAddress_A'.")

if __name__=="__main__":
    run_change_address_detection()