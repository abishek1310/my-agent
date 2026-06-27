# Model Selection Rationale

## Architecture: Local + Frontier Hybrid

| Task | Model | Reason |
|------|-------|--------|
| Agent planning / reasoning | Claude (claude-sonnet-4-6) | Best multi-step reasoning; handles ambiguous inputs reliably |
| Tool-calling sub-tasks | Llama 3.1 (local via Ollama) | Reliable structured JSON output; free; runs offline; protects user data |
| Lightweight text generation | Mistral (local via Ollama) | Fast and cheap for summarization steps that don't call tools |

## Cost / Latency / Quality Tradeoffs

**Llama 3.1 (local):**
- Cost: $0 — runs on-device
- Latency: ~1–2 s on CPU, faster on GPU
- Quality: Strong at structured tool calls; weaker at complex multi-step reasoning

**Claude (frontier):**
- Cost: ~$0.003 / 1K tokens (Sonnet)
- Latency: ~1–3 s API round-trip
- Quality: Best-in-class for planning, synthesis, and ambiguous reasoning

**Mistral (local):**
- Cost: $0
- Latency: <1 s for short completions
- Quality: Good for simple text gen; unreliable for structured tool calls

## Decision

Route the outer agent loop (planning, final synthesis) through Claude using the $50 event credits.
Keep all repetitive tool-calling sub-tasks on Llama 3.1 to minimize API spend.
Use Mistral only for lightweight summarization steps with no tool use.