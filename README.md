# Smart Expense & Budget Analyzer

A Python web application that reads bank transaction exports, categorizes expenses automatically, and provides an interactive dashboard alongside an AI financial assistant. Instead of dumping all logic into a single file, this project is built using a modular architecture to keep data processing, categorization, and the AI components completely separate from the user interface.

---

## Core Features

- **Data Pipeline & Validation:** Uploads raw CSV files, automatically converts data types via `pandas`, and catches malformed files or missing columns gracefully before the app can crash.
- **Smart Keyword Categorizer:** Maps descriptions to financial categories (Food, Transport, Shopping, etc.) using an efficient dictionary-lookup system that is easy to update and scale.
- **Interactive Dashboard:** Filter transactions by specific months or categories in real-time, with KPIs updating dynamically.
- **Data Visualizations:** Built-in `Plotly` charts displaying a breakdown of spending shares (donut chart) and daily expense trends over time (line chart).
- **AI Data Agent:** A native chat interface using OpenAI's `gpt-4o-mini` model. Instead of uploading raw files to the cloud, the app feeds a structured text summary into the prompt, allowing you to ask specific questions about your spending.

---

## Tech Stack

| Area | Technology |
|---|---|
| Language | Python 3.10+ |
| Data Analysis | pandas |
| Web Interface | Streamlit |
| Charts | Plotly Express |
| AI Integration | OpenAI API |
| Environment Security | python-dotenv |

---

## Project Structure

```
smart-expense-analyzer/
│
├── .streamlit/             # UI theme settings (Dark Mode configuration)
├── data/                   # Local CSV storage for testing
├── modules/                # Core business logic (UI independent)
│   ├── analytics.py        # Pandas math, aggregations, and KPI calculations
│   ├── categorizer.py      # Keyword matching execution logic
│   └── insights.py         # OpenAI connection and chat handling
│
├── app.py                  # Main orchestrator and Streamlit UI layout
├── .env                    # Local environment variables (API keys)
├── .gitignore              # Prevents security keys and venv from leaking to GitHub
└── requirements.txt        # Project dependencies
```

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/smart-expense-analyzer.git
cd smart-expense-analyzer
```

### 2. Set up a virtual environment

```bash
# Create the environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a file named `.env` in the root directory and add your OpenAI key:

```
OPENAI_API_KEY=your_actual_key_here
```

> **Note:** The `.env` file is already added to `.gitignore` and will never be pushed to your public repository.

### 5. Run the application

```bash
streamlit run app.py
```