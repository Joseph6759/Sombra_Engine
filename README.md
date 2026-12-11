# Project Sombra: Blockchain Forensics & Threat Analysis Engine

An advanced, modular Python framework designed to trace cryptocurrency money laundering, identify ransomware cash-out hubs, and visualize complex blockchain networks.

## 🛠️ Architecture & Technologies
* **Python (Pandas, NetworkX):** For graph generation, centrality analysis, and heuristics.
* **SQLite:** For structured relational storage of the blockchain ledger.
* **Flask & HTML/CSS:** For the interactive intelligence dashboard.
* **Folium:** For geospatial threat mapping.
* **FPDF:** For generating automated classified PDF reports.

## 🚀 Core Modules
* `sombra_generator.py`: Generates a synthetic blockchain ledger with injected criminal patterns.
* `heuristics.py`: Detects Peel Chains and groups wallets based on Common Input Ownership.
* `threat_intel.py`: Cross-references wallets against known darknet/ransomware databases.
* `advanced_forensics.py`: Calculates Betweenness Centrality (finding the mastermind) and Taint Analysis (contamination scoring).
* `real_geo_mapper.py`: Dynamically traces the path of funds and maps them globally using Folium.
* `app.py`: The Flask backend serving the intelligence dashboard.
* `generate_pdf.py`: Exports a classified forensic PDF report.

## ⚙️ How to Run
1. Clone the repository: `git clone https://github.com/YourUsername/SOMBRA_ENGINE.git`
2. Install dependencies: `pip install pandas networkx flask folium fpdf colorama`
3. Generate the ledger: `python sombra_generator.py`
4. Run the heuristics: `python heuristics.py`
5. Launch the dashboard: `python app.py`
6. Open `http://127.0.0.1:5007` in your browser.

## 📊 Key Visuals
*(Upload screenshots of your dashboard and geo-map here once uploaded)*
