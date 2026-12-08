# Sankranthi Sentiment Analysis – 2027

## 1. Project Overview

The Sankranthi Sentiment Analysis project focuses on analyzing cultural, business, and agricultural harvesting sentiments related to the Sankranthi/Pongal festival across South India.

This project uses Artificial Intelligence to explore festival-related trends and expectations across five South Indian states.

## 2. Project Objectives

- Analyze cultural sentiments associated with Sankranthi.
- Understand business and shopping expectations.
- Explore agricultural and harvesting-related sentiments.
- Identify regional differences in festival expectations.
- Generate a structured sentiment analysis report.

## 3. Regions Covered

- Andhra Pradesh
- Telangana
- Tamil Nadu
- Karnataka
- Kerala

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | AI application workflow |
| Google Gemini AI | AI-powered analysis |
| Pydantic | Data validation |
| Python Dotenv | Environment configuration |
| JSON | Report storage |

## 5. Project Workflow

1. Define festival research requirements.
2. Prepare prompts for sentiment analysis.
3. Connect Google Gemini AI using LangChain.
4. Generate cultural, business, and harvesting insights.
5. Validate structured responses using Pydantic.
6. Save the generated report in JSON format.

## 6. Project Structure

```text
Sankranthi_Sentiment_Analysis/
│
├── main.py
├── models.py
├── prompts.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
└── output/
    └── research_notes.txt
```

## 7. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/Kgayathri123/Sankranthi-Sentiment-Analysis.git
```

### Step 2: Navigate to the project folder

```bash
cd Sankranthi-Sentiment-Analysis
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure the API key

Create a `.env` file in the project directory.

Add your Gemini API key:

```env
GOOGLE_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash
```

Replace the placeholder with your actual API key. Never upload the `.env` file to GitHub.

### Step 7: Run the project

```bash
python main.py
```

## 8. Output

The application generates a structured JSON report containing festival-related sentiment analysis.

The report focuses on:

- Cultural expectations
- Business and shopping trends
- Agricultural and harvesting sentiments
- Regional festival insights

Generated files are stored in the `output/` directory.

## 9. Future Enhancements

- Develop an interactive Streamlit dashboard.
- Add sentiment comparison charts.
- Integrate additional research sources.
- Expand the analysis to more Indian states.
- Improve regional trend visualization.

## 10. Author

**Kadali Gayithri**

B.Tech – Computer Science and Engineering

## GitHub Repository

https://github.com/Kgayathri123/Sankranthi-Sentiment-Analysis
