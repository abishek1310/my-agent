"""PDF Document Processing Agent — Deep Agent scaffold."""
import os
from deepagents import create_deep_agent

# ── Tools ──────────────────────────────────────────────────────────────────
def extract_pdf(path: str) -> str:
    """Extract text from a PDF file and return it as markdown."""
    import subprocess, sys
    result = subprocess.run(
        [sys.executable, "my-skill/scripts/extract.py", path],
        capture_output=True, text=True
    )
    return result.stdout or result.stderr

def summarize_text(text: str) -> str:
    """Return a bullet-point summary of the provided text (handled by the LLM)."""
    return text  # LLM will summarize; tool just passes the content through

# ── Agent ──────────────────────────────────────────────────────────────────
agent = create_deep_agent(
    tools=[extract_pdf, summarize_text],
    instructions=(
        "You are a document-processing agent. "
        "When given a PDF path, use extract_pdf to read it, "
        "then produce a clean markdown summary with key points."
    ),
    # model="claude-sonnet-4-6",  # uncomment + set ANTHROPIC_API_KEY to use Claude
)

if __name__ == "__main__":
    pdf = input("Enter PDF path: ").strip()
    result = agent.invoke({"messages": [{"role": "user", "content": f"Extract and summarize {pdf}"}]})
    print(result)