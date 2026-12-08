# Sankranthi Festival Sentiment Analysis

An automated research project using Python, LangChain and Google Gemini to
analyse cultural, business and harvesting sentiment for the Sankranti/Pongal
season across Andhra Pradesh, Telangana, Tamil Nadu, Kerala and Karnataka.

## Features

- Identifies relevant commercial and agricultural regions.
- Uses Gemini with Google Search grounding for current research.
- Investigates agriculture, market, weather, consumer and regional news sources.
- Classifies cultural, business and harvesting sentiment.
- Validates the final structure with Pydantic.
- Saves a JSON report, research notes and response metadata.
- Uses environment variables for API-key security.

## Project structure

```text
Sankranthi_Sentiment_Analysis/
├── main.py
├── prompts.py
├── models.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── output/
    └── .gitkeep
```

## Requirements

- Python 3.10 or newer
- Google AI Studio API key
- Internet connection

## Setup (Windows / VS Code)

1. Extract or clone this repository.
2. Open the project folder in VS Code.
3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate it:

   ```bash
   .venv\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Copy `.env.example` to `.env`.
7. Add your Google AI Studio API key to `.env`:

   ```env
   GOOGLE_API_KEY=your_actual_api_key
   GEMINI_MODEL=gemini-2.5-flash
   ```

8. Run:

   ```bash
   python main.py
   ```

## Generated files

The program creates these files in `output/`:

- `sankranthi_sentiment.json` — validated final report.
- `research_notes.txt` — Gemini's grounded research response.
- `grounding_metadata.json` — response metadata, where supplied by the API.

## Research and evidence limitations

Google Search grounding lets Gemini search for and use web information, but it
does not guarantee that every relevant website is accessed or that all claims
are independently verified. Review the research notes and metadata, check
source URLs and publication dates, and treat forecasts as forecasts rather
than observed facts. The model is instructed to mark insufficient evidence
instead of inventing data.

Festival customs vary by state and region. Kerala's seasonal observances and
Karnataka's regional harvest traditions should not be treated as identical to
Andhra Pradesh, Telangana or Tamil Nadu.

## Security

- Never commit `.env` or publish your API key.
- `.gitignore` excludes `.env`.
- If a key is accidentally committed, revoke it in Google AI Studio and create
  a new one.
- Follow Google Gemini API terms, quotas and usage policies.

## LangChain APIs used

- `ChatGoogleGenerativeAI` for Gemini.
- `bind_tools([{"google_search": {}}])` for Gemini Google Search grounding.
- `with_structured_output(..., method="json_schema")` for Pydantic JSON output.

Grounded research and structured-output generation are separate calls because
Gemini native Google Search tools and constrained JSON output are handled in
separate stages in this workflow.
