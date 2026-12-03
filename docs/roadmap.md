# FABLE 6 roadmap

## Phase 0: Foundation
- [x] Repository structure and packaging
- [x] Minimal API and honest readiness reporting
- [x] Initial tests
- [ ] Continuous integration

## Phase 1: Baseline inference
- [ ] Select an open-weight base model based on license, quality, memory, and serving requirements
- [ ] Add a real inference backend
- [ ] Add model loading and generation tests
- [ ] Document hardware requirements

## Phase 2: Evaluation
- [ ] Implement benchmark runner and versioned task definitions
- [ ] Add exact-match and execution-based graders
- [ ] Add reproducible result export
- [ ] Establish baseline scores

## Phase 3: Capability improvements
- [ ] Retrieval experiments
- [ ] Tool-use and verification experiments
- [ ] Curated supervised fine-tuning
- [ ] LoRA/QLoRA experiments where feasible
- [ ] Ablation studies and regression tests

## Phase 4: Research claims
- [ ] Compare against selected reference models under controlled conditions
- [ ] Publish model card, limitations, and full evaluation results
- [ ] Make no broad superiority claim unless evidence supports it
