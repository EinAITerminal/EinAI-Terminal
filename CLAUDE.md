# EinAI Terminal — Project Context

## What is this

AI agent on-chain behavior analysis engine for Solana. Monitors autonomous agent wallets, scores their neural efficiency, and classifies them NEURAL → SYNC → ACTIVE → IDLE → DRIFT → VOID.

Different from token analyzers — this analyzes AI agents themselves, not token launches.

## Stack

- **Python 3.10+** — Core engine, 3 analyzers, 2 agents, 103+ tests
- **TypeScript 5.4** — CLI terminal tool
- **Vue 3 + Vite** — Matrix-style live dashboard
- **FastAPI** — REST API server
- **Docker** — Containerized deployment

## Architecture

```
AgentSignal (input)
    ↓
EinEngine
  ├→ NeuralAnalyzer   (10 patterns, weight 0.25)
  ├→ BehaviorAnalyzer (interaction breadth, weight 0.25)
  ├→ EfficiencyAnalyzer (success/fee/pnl, weight 0.20)
  ├→ PatternAgent     (token ecosystem, weight 0.20)
  └→ ThreatAgent      (penalty scoring, weight 0.10)
    ↓
AgentReport (verdict + ein_score + patterns)
```

## Key Files

| Path | Role |
|------|------|
| einai/models.py | AgentSignal, NeuralMetrics, AgentReport |
| einai/engine.py | EinEngine — orchestrates all analyzers |
| einai/analyzers/ | 3 analyzer modules |
| einai/agents/ | 2 agent modules |
| einai/server.py | FastAPI REST endpoints |

## Verdict Thresholds

| Verdict | Score |
|---------|-------|
| NEURAL  | ≥ 90  |
| SYNC    | ≥ 75  |
| ACTIVE  | ≥ 60  |
| IDLE    | ≥ 40  |
| DRIFT   | ≥ 20  |
| VOID    | < 20  |

## Neural Patterns (10)

high_activity, broad_reach, compute_heavy, multi_program,
high_success, low_fee, profitable, diverse_instructions,
token_active, cross_program
