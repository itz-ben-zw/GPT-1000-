# Evaluation protocol

## Purpose

Measure model capability without confusing a capable base model with a capable surrounding application.

## Evaluation tracks

- Reasoning and multi-step problem solving
- Mathematics and symbolic/numeric accuracy
- Code generation and execution-based correctness
- Instruction following and constraint adherence
- Factuality, calibration, and abstention
- Robustness, prompt-injection resistance, and safety

## Required experiment metadata

Every run must record:

- Exact model name, revision, and weight quantization
- Dataset name, version, license, and split
- Prompt template and system instructions
- Decoding parameters and random seed
- Hardware, runtime, and software versions
- Number of examples, score, uncertainty interval, and failure examples

## Comparison rules

1. Use identical test examples and equivalent prompting where licensing and access permit.
2. Keep benchmark development data separate from the final held-out test set.
3. Do not tune prompts on the held-out set.
4. Report per-task scores, not only a single aggregate.
5. Run repeated trials when decoding is stochastic.
6. Label tool-assisted, retrieval-assisted, and base-model results separately.
7. Do not claim superiority over GPT-5.2 without a reproducible, fair, independently checkable comparison.

## Result format

Store machine-readable results as JSON with the model revision, evaluation configuration, aggregate metrics, per-task metrics, and run timestamp. Preserve raw outputs for audit, subject to dataset terms and privacy requirements.
