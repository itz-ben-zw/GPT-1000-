# FABLE 6

**An open research project for building, evaluating, and improving language-model systems.**

FABLE 6 is not claimed to outperform GPT-5.2 today. The project is designed to make that goal measurable: establish reproducible baselines, build a reliable inference and evaluation stack, and improve model capability through carefully tested experiments.

## Project principles

- **Evidence over hype:** every capability claim must be backed by a reproducible evaluation.
- **Model first, system second:** distinguish base-model intelligence from gains provided by retrieval, tools, and orchestration.
- **Reproducibility:** record model identifiers, dataset versions, prompts, decoding settings, seeds, and results.
- **Safety and reliability:** test refusal behavior, prompt-injection resistance, privacy boundaries, and factual calibration.
- **Hardware realism:** support small local experiments while keeping larger training workloads portable to rented compute.

## Initial roadmap

1. Repository foundation, API contracts, tests, and benchmark format.
2. Baseline open-weight model integration.
3. Evaluation harness for reasoning, mathematics, coding, instruction following, and factuality.
4. Retrieval and tool-use experiments, evaluated separately from base-model scores.
5. Fine-tuning experiments (LoRA/QLoRA where appropriate).
6. Ablations, error analysis, and model/system cards.

## Quick start

Requires Python 3.11 or newer.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
uvicorn fable6.api:app --reload
```

Check the service:

```bash
curl http://127.0.0.1:8000/health
```

The initial API exposes health and project metadata. Model inference is deliberately not faked: a model backend will be added only when its weights and runtime are configured.

## Repository layout

```text
src/fable6/
  api.py             FastAPI application and health endpoint
  config.py          Environment-based configuration
  schemas.py         Versioned request/response contracts
  providers/
    base.py          Model-provider interface
tests/
  test_api.py
docs/
  evaluation.md      Benchmark methodology and reporting rules
  roadmap.md
```

## Evaluation standard

See [docs/evaluation.md](docs/evaluation.md). Never compare scores from different datasets, prompt formats, sampling settings, or evaluation protocols as if they were directly equivalent. Report uncertainty and failure cases, not just the headline score.

## Status

Early foundation. No trained FABLE checkpoint or GPT-5.2 comparison is claimed yet.

## License

MIT. See [LICENSE](LICENSE).
