from typing import Literal
from pydantic import BaseModel, Field, HttpUrl, ConfigDict


SentimentLabel = Literal[
    "Positive", "Negative", "Neutral", "Insufficient Data"
]


class EvidenceItem(BaseModel):
    claim: str = Field(description="Specific factual observation supporting the analysis")
    source_url: str = Field(description="URL of the source; empty only if unavailable")
    publication_date: str = Field(description="Publication date in YYYY-MM-DD or Unknown")
    evidence_type: Literal["Observed", "Forecast", "Context"]


class WebsiteSource(BaseModel):
    website_name: str
    url: str
    source_category: str
    information_available: str
    relevant_regions: list[str] = Field(default_factory=list)
    accessed_in_research: bool
    limitation: str = ""


class Sentiment(BaseModel):
    category: Literal["Cultural", "Business", "Harvesting"]
    classification: SentimentLabel
    explanation: str
    evidence: list[EvidenceItem] = Field(default_factory=list)
    confidence: Literal["High", "Medium", "Low"]
    data_status: Literal["Observed", "Forecast", "Mixed", "Insufficient Data"]


class BusinessRegion(BaseModel):
    region_name: str
    state: str
    business_activities: list[str] = Field(default_factory=list)
    agricultural_activities: list[str] = Field(default_factory=list)
    business_opportunities: list[str] = Field(default_factory=list)
    rationale: str


class StateAnalysis(BaseModel):
    state: Literal[
        "Andhra Pradesh", "Telangana", "Tamil Nadu", "Kerala", "Karnataka"
    ]
    festival_name: str
    cultural_sentiment: Sentiment
    business_sentiment: Sentiment
    harvesting_sentiment: Sentiment
    business_regions: list[BusinessRegion] = Field(default_factory=list)
    websites: list[WebsiteSource] = Field(default_factory=list)


class ConsolidatedReport(BaseModel):
    model_config = ConfigDict(extra="forbid")

    festival: str
    festival_year: int
    analysis_date: str
    overall_summary: str
    states: list[StateAnalysis]
    major_business_opportunities: list[str] = Field(default_factory=list)
    major_risks: list[str] = Field(default_factory=list)
    methodology_notes: list[str] = Field(default_factory=list)
