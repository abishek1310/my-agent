# PDF Document Processing Agent

An AI agent that extracts and summarizes content from PDF files using a local + frontier model hybrid.

## Setup

```bash
pip install deepagents pdfplumber
ollama pull llama3.1
```

Set your Anthropic API key (for Claude):
```bash
set ANTHROPIC_API_KEY=your-key-here
```

## Run

```bash
python agent.py
```

## Skill

The `my-skill/` folder contains the skills-ref-validated skill spec. Validate it with:

```bash
python -c "from skills_ref import cli; cli.main()" -- validate ./my-skill
```

## License

MIT