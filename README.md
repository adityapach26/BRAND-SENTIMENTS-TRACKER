🚀 Real-Time Brand Sentiment Tracker
A Python-based data pipeline that fetches live news coverage for any global brand and performs automated sentiment analysis to visualize public perception.

📌 Project Overview
This project was built to bridge the gap between raw web data and actionable business insights. It automates the process of data collection, cleaning, and heuristic analysis—key stages in any Machine Learning lifecycle.

🛠️ The Pipeline
Data Ingestion: Connects to the NewsAPI to fetch the latest 100+ articles for a user-defined keyword.

Data Engineering: Uses Pandas to transform messy JSON responses into a structured CSV "Data Warehouse."

Heuristic Analysis: Implements a custom Sentiment Engine that scores headlines based on a weighted lexicon of positive and negative indicators.

Data Visualization: Generates a real-time Matplotlib report (Pie Chart) showing the distribution of sentiment.

💻 Tech Stack
Language: Python 3.x

Data Handling: Pandas, NumPy

APIs: NewsAPI (RESTful API)

Visualization: Matplotlib

Tools: Requests, CSV, OS

📈 Key Features
Dynamic Input: Analyze any company or topic (Tesla, NVIDIA, Bitcoin, etc.) in seconds.

Automated Cleaning: Automatically filters out "Removed" or empty articles to ensure high data quality.

Modular Architecture: Separated into fetcher.py, analyzer.py, and visualizer.py for professional-grade maintainability.

🚀 How to Run
Clone the repo:
git clone https://github.com/YOUR_USERNAME/brand-sentiment-tracker.git

Install dependencies:
pip install -r requirements.txt

Add your API key in fetcher.py.

Run the main script:
python main.py

🔮 Future Roadmap (AI/ML Path)
[ ] Model Upgrade: Replace the manual lexicon with VADER or a HuggingFace Transformer (BERT) for deeper linguistic understanding.

[ ] Web Deployment: Wrap the logic in a Streamlit dashboard for a live UI.

[ ] Time-Series Analysis: Track how sentiment for a brand changes over a 7-day period.