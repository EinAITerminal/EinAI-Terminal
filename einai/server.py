from fastapi import FastAPI
from pydantic import BaseModel

from .engine import EinEngine
from .models import EinVerdict

app = FastAPI(title="EinAI Terminal", version="1.0.0")
_engine = EinEngine()


class AgentSignalRequest(BaseModel):
    wallet_address: str
    agent_id: str
    tx_count_24h: int
    unique_interactions: int
    compute_units_used: int
    program_calls: int
    success_rate: float
    avg_tx_fee_sol: float
    pnl_24h_sol: float
    instruction_diversity: float
    token_programs_used: int
    cross_program_invocations: int


@app.post("/evaluate")
def evaluate(req: AgentSignalRequest):
    from .models import AgentSignal
    signal = AgentSignal(**req.model_dump())
    report = _engine.evaluate(signal)
    return {
        "report_id":     report.report_id,
        "wallet_address": report.wallet_address,
        "agent_id":       report.agent_id,
        "verdict":        report.verdict,
        "ein_score":      report.ein_score,
        "neural_stage":   report.neural_stage,
        "patterns":       report.patterns,
        "metrics": {
            "neural_score":      report.metrics.neural_score,
            "behavior_index":    report.metrics.behavior_index,
            "efficiency_rating": report.metrics.efficiency_rating,
            "pattern_coherence": report.metrics.pattern_coherence,
            "threat_signal":     report.metrics.threat_signal,
        },
        "timestamp": report.timestamp,
    }


@app.get("/health")
def health():
    return {"status": "online", "engine": "EinAI Terminal v1.0.0"}


@app.get("/verdicts")
def verdicts():
    return [v.value for v in EinVerdict]
