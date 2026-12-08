from datetime import date

def get_festival_year(today: date | None = None) -> int:
    """Return the next Sankranti/Pongal season year (mid-January)."""
    today = today or date.today()
    return today.year if today <= date(today.year, 1, 14) else today.year + 1


def build_research_prompt(festival_year: int) -> str:
    return f"""
You are a careful South Indian festival, agriculture and business research analyst.

OBJECTIVE
Research the cultural, business/consumer and harvesting sentiment for the
Sankranti/Pongal season in {festival_year} across:
Andhra Pradesh, Telangana, Tamil Nadu, Kerala and Karnataka.

SUBTASK A — BUSINESS REGIONS
For each state identify relevant cities, districts, agricultural belts and
commercial regions. Consider retail/wholesale markets, textiles, groceries,
sweets, rice, sugarcane, tourism and local festival activity. Explain why
each region is relevant. Do not imply every listed city has equal importance.

SUBTASK B — SOURCES / WEBSITES
Identify websites that can provide evidence for the regions and topics.
Prioritise official sources and established publishers, including:
- AGMARKNET (agmarknet.gov.in): mandi prices and arrivals
- eNAM (enam.gov.in): agricultural market information
- IMD (mausam.imd.gov.in): weather
- Google Trends (trends.google.com): search interest
- PIB (pib.gov.in): official announcements
- State agriculture / horticulture / marketing department websites
- Established regional and national news organisations
For each source give its exact URL, what it can substantiate, applicable
region/state, and whether it was actually accessed in this research.
A source directory alone is not evidence of a specific sentiment.

SUBTASK C — THREE SENTIMENT DIMENSIONS
For every state assess:
1. Cultural sentiment: local traditions, participation, travel, events and
   family/community celebrations.
2. Business sentiment: consumer shopping, textiles, groceries, sweets,
   retail, travel and tourism demand.
3. Harvesting sentiment: crop condition/availability, paddy/rice, sugarcane,
   other locally relevant crops, mandi arrivals, prices and weather.

For each dimension classify as exactly one of:
Positive, Negative, Neutral, Insufficient Data.
Provide a short evidence-based explanation, evidence items, source URLs,
confidence (High/Medium/Low), and whether the finding is Observed or Forecast.
Do not infer sentiment from a festival's popularity alone.

SUBTASK D — CONSOLIDATION
Compare all five states. Identify business opportunities, risks, key
agricultural regions and evidence gaps. Separate observed facts from forecasts.

IMPORTANT QUALITY RULES
- Use current and relevant information for the {festival_year} festival season.
- Include publication/access dates where available.
- Never invent numbers, prices, sales growth, crop output or URLs.
- If data is missing, classify it as Insufficient Data.
- Distinguish source availability from a source actually consulted.
- Do not claim a website was accessed unless its content was returned by search.
- Kerala has distinct regional traditions; do not assume it celebrates Pongal
  identically to Tamil Nadu or Sankranti identically to Andhra Pradesh.
- Karnataka has regional observances and harvest traditions; describe local
  context accurately.
- Use Indian rupees (INR) when monetary values are reported.
- Give concise reasoning summaries, not private hidden chain-of-thought.
- Return factual, cautious research. State uncertainty explicitly.
"""
