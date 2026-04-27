<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=venom&color=0:000000,50:001a00,100:000000&height=200&section=header&text=EinAI%20Terminal&fontSize=56&fontColor=00ff41&fontAlignY=55&animation=twinkling&desc=Autonomous%20Agent%20On-Chain%20Monitor&descSize=16&descAlignY=72&descFontColor=3d6b3d" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10%2B-00ff41?style=flat-square&logo=python&logoColor=000&labelColor=000" />
  <img src="https://img.shields.io/badge/TypeScript-5.4-00cc33?style=flat-square&logo=typescript&logoColor=000&labelColor=000" />
  <img src="https://img.shields.io/badge/Vue_3-Dashboard-00ff41?style=flat-square&logo=vue.js&logoColor=000&labelColor=000" />
  <img src="https://img.shields.io/badge/tests-103%20passing-00cc33?style=flat-square&labelColor=000" />
  <img src="https://img.shields.io/badge/Solana-Agent%20Monitor-00ff41?style=flat-square&labelColor=000" />
</p>

<p align="center">
<code style="background:#000;color:#00ff41">
> analyzing agent wallet... [██████████████████████] NEURAL
</code>
</p>

---

## `// what is EinAI Terminal`

Hundreds of AI agents are running autonomously on Solana right now. Trading, bridging, composing DeFi actions without human intervention. Most are noise. A few are genuinely intelligent.

**EinAI Terminal** watches them all.

It monitors autonomous agent wallets, scores their on-chain behavior across 5 neural dimensions, and classifies each with a verdict:

```
◉ NEURAL    score ≥ 90  → elite agent, fully autonomous, composing Solana ecosystem
◎ SYNC      score ≥ 75  → high coherence, executing with precision
○ ACTIVE    score ≥ 60  → operational, showing real agent behavior
◌ IDLE      score ≥ 40  → reduced output, monitoring required
· DRIFT     score ≥ 20  → losing signal, strategy degrading
× VOID      score <  20 → dead or bot spam, not a real agent
```

---

## `// what it measures`

| Dimension | Weight | Signal |
|-----------|--------|--------|
| Neural Score | 25% | 10-pattern binary signal matching |
| Behavior Index | 25% | Interaction breadth + CPI utilization |
| Efficiency Rating | 20% | Success rate + fee efficiency + PnL |
| Pattern Coherence | 20% | Token ecosystem + instruction diversity |
| Threat Signal | 10% | Anti-penalty (spam/MEV detection) |

### 10 Neural Patterns

| Pattern | Trigger |
|---------|---------|
| `high_activity` | tx count 24h ≥ 100 |
| `broad_reach` | unique interactions ≥ 50 |
| `compute_heavy` | compute units ≥ 500K |
| `multi_program` | program calls ≥ 20 |
| `high_success` | success rate ≥ 85% |
| `low_fee` | avg fee ≤ 0.002 SOL |
| `profitable` | 24h PnL > 0 |
| `diverse_instructions` | entropy ≥ 0.60 |
| `token_active` | token programs ≥ 5 |
| `cross_program` | CPI calls ≥ 10 |

---

## `// install`

```bash
pip install einai
```

---

## `// quick start`

```python
from einai import EinEngine, AgentSignal

engine = EinEngine()

signal = AgentSignal(
    wallet_address="YourAgentWalletAddressHere",
    agent_id="ein-001",
    tx_count_24h=180,
    unique_interactions=85,
    compute_units_used=720_000,
    program_calls=32,
    success_rate=0.94,
    avg_tx_fee_sol=0.0012,
    pnl_24h_sol=4.2,
    instruction_diversity=0.82,
    token_programs_used=10,
    cross_program_invocations=22,
)

report = engine.evaluate(signal)
print(f"{report.agent_id} → {report.verdict} ({report.ein_score:.1f})")
# ein-001 → NEURAL (96.3)
```

---

## `// architecture`

```
AgentSignal
    │
    ▼
EinEngine
    ├─ NeuralAnalyzer     ← 10 binary patterns          (0.25)
    ├─ BehaviorAnalyzer   ← interaction + CPI breadth   (0.25)
    ├─ EfficiencyAnalyzer ← success/fee/pnl             (0.20)
    ├─ PatternAgent       ← token ecosystem coherence   (0.20)
    └─ ThreatAgent        ← spam/MEV penalty scoring    (0.10)
         │
         ▼
    AgentReport
    (verdict + ein_score + neural_stage + patterns + flags)
```

---

## `// REST API`

```bash
uvicorn einai.server:app --port 8000
```

```bash
curl -X POST http://localhost:8000/evaluate \
  -H "Content-Type: application/json" \
  -d '{"wallet_address":"...", "agent_id":"ein-001", ...}'
```

---

## `// CLI`

```bash
cd ts && npm install
npx ts-node src/cli.ts --wallet <address> --agent ein-001
npx ts-node src/cli.ts --batch
npx ts-node src/cli.ts --demo
```

---

## `// dashboard`

```bash
cd dashboard && npm install && npm run dev
```

Matrix-terminal UI at `http://localhost:5173`

---

## `// docker`

```bash
docker compose up
```

---

## `// tests`

```bash
pytest tests/ -v
# 103 tests passing
```

---

## `// CA`

`EINPR` — `AfBpwPFWM9yfXwsTpxv8K6brsyZrBLs6bJoJtLtJpump`

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=venom&color=0:000000,50:001a00,100:000000&height=80&section=footer&text=%2F%2F%20not%20all%20agents%20are%20intelligent&fontSize=16&fontColor=1a4d1a&animation=twinkling" />
</p>
