import json
import logging
import os
import sys
from datetime import date
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import ValidationError

from models import ConsolidatedReport
from prompts import build_research_prompt, get_festival_year


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"
REPORT_PATH = OUTPUT_DIR / "sankranthi_sentiment.json"
RESEARCH_PATH = OUTPUT_DIR / "research_notes.txt"
METADATA_PATH = OUTPUT_DIR / "grounding_metadata.json"

EXPECTED_STATES = {
    "Andhra Pradesh", "Telangana", "Tamil Nadu", "Kerala", "Karnataka"
}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger("sankranthi_sentiment")


def setup_environment() -> tuple[str, str]:
    """Load credentials and configuration from .env / environment."""
    load_dotenv(BASE_DIR / ".env")
    api_key = os.getenv("GOOGLE_API_KEY", "").strip()
    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()

    if not api_key or api_key == "your_gemini_api_key_here":
        raise RuntimeError(
            "GOOGLE_API_KEY is missing. Copy .env.example to .env "
            "and add your Google AI Studio API key."
        )
    return api_key, model_name


def create_model(api_key: str, model_name: str) -> ChatGoogleGenerativeAI:
    """Create the LangChain Gemini chat model."""
    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=0,
        max_retries=2,
        timeout=120,
    )


def extract_text(message: Any) -> str:
    """Safely extract text from a LangChain AIMessage."""
    content = getattr(message, "content", "")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        chunks = []
        for item in content:
            if isinstance(item, dict):
                text = item.get("text")
                if text:
                    chunks.append(str(text))
            elif isinstance(item, str):
                chunks.append(item)
        return "\n".join(chunks)
    return str(content)


def json_safe(value: Any) -> Any:
    """Convert metadata values into JSON-serializable values."""
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, dict):
        return {str(k): json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_safe(v) for v in value]
    if hasattr(value, "model_dump"):
        return json_safe(value.model_dump())
    return str(value)


def run_grounded_research(model: ChatGoogleGenerativeAI, festival_year: int):
    """
    First call: use Gemini's native Google Search grounding.
    Native search tools and JSON-schema structured output are deliberately
    run in separate calls for compatibility.
    """
    prompt = build_research_prompt(festival_year)
    response = model.invoke(prompt)

    research_text = extract_text(response)
    if not research_text.strip():
        raise RuntimeError("Gemini returned an empty research response.")

    metadata = getattr(response, "response_metadata", {}) or {}
    additional = getattr(response, "additional_kwargs", {}) or {}

    return research_text, {
        "response_metadata": json_safe(metadata),
        "additional_kwargs": json_safe(additional),
    }


def build_structured_report(
    model: ChatGoogleGenerativeAI,
    research_text: str,
    festival_year: int,
) -> ConsolidatedReport:
    """Second call: convert grounded research into a validated Pydantic object."""
    structured_model = model.with_structured_output(
        ConsolidatedReport,
        method="json_schema",
    )

    instruction = f"""
Convert the grounded research below into the requested JSON schema.

Festival year: {festival_year}
Analysis date: {date.today().isoformat()}

Requirements:
- Include exactly these five states: Andhra Pradesh, Telangana, Tamil Nadu,
  Kerala and Karnataka.
- Preserve URLs and evidence from the research.
- Never manufacture evidence, statistics, source access or publication dates.
- Use Insufficient Data where the evidence does not support a classification.
- Distinguish Observed findings from Forecast findings.
- Use concise evidence summaries, not hidden chain-of-thought.
- Return only fields defined by the schema.

GROUNDED RESEARCH:
{research_text}
"""
    result = structured_model.invoke(instruction)

    if not isinstance(result, ConsolidatedReport):
        result = ConsolidatedReport.model_validate(result)

    actual_states = {item.state for item in result.states}
    if actual_states != EXPECTED_STATES or len(result.states) != 5:
        raise ValueError(
            "The report must contain each of the five required states exactly once."
        )

    # Basic URL sanity check; Pydantic schema also enforces field types.
    for state in result.states:
        for website in state.websites:
            if not website.url.startswith(("https://", "http://")):
                raise ValueError(
                    f"Invalid website URL for {website.website_name}: {website.url}"
                )

    result.festival_year = festival_year
    result.analysis_date = date.today().isoformat()
    return result


def save_outputs(
    report: ConsolidatedReport,
    research_text: str,
    grounding_metadata: dict,
) -> None:
    """Write outputs safely using temporary files then atomic replacement."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    outputs = [
        (REPORT_PATH, json.dumps(
            report.model_dump(mode="json"),
            indent=2,
            ensure_ascii=False
        )),
        (RESEARCH_PATH, research_text),
        (METADATA_PATH, json.dumps(
            json_safe(grounding_metadata),
            indent=2,
            ensure_ascii=False
        )),
    ]

    for destination, content in outputs:
        temp_path = destination.with_suffix(destination.suffix + ".tmp")
        temp_path.write_text(content, encoding="utf-8")
        temp_path.replace(destination)


def main() -> int:
    try:
        api_key, model_name = setup_environment()
        festival_year = get_festival_year()

        logger.info("Starting Sankranthi/Pongal analysis for %s", festival_year)
        model = create_model(api_key, model_name)

        research_text, metadata = run_grounded_research(
            model, festival_year
        )
        logger.info("Grounded research response received.")

        report = build_structured_report(
            model, research_text, festival_year
        )
        logger.info("Pydantic validation completed.")

        save_outputs(report, research_text, metadata)
        logger.info("JSON report saved to %s", REPORT_PATH)
        print(f"\nSuccess! Report created: {REPORT_PATH}")
        print(f"Research notes: {RESEARCH_PATH}")
        print(f"Grounding metadata: {METADATA_PATH}")
        return 0

    except (RuntimeError, ValueError, ValidationError) as exc:
        logger.error("Project could not complete: %s", exc)
        return 1
    except Exception:
        logger.exception("Unexpected error while running the analysis.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
