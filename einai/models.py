from dataclasses import dataclass
from enum import Enum


class EinVerdict(str, Enum):
    NEURAL    = "NEURAL"
    SYNC      = "SYNC"
    ACTIVE    = "ACTIVE"
    IDLE      = "IDLE"
    DRIFT     = "DRIFT"
    VOID      = "VOID"


@dataclass
class AgentSignal:
    wallet_address: str
    agent_id: str
    tx_count_24h: int
    unique_interactions: int
    compute_units_used: int
    program_calls: int
    success_rate: float             # 0.0–1.0
    avg_tx_fee_sol: float
    pnl_24h_sol: float
    instruction_diversity: float    # 0.0–1.0 Shannon-entropy normalized
    token_programs_used: int
    cross_program_invocations: int


@dataclass
class NeuralMetrics:
    neural_score: float        # weight 0.25
    behavior_index: float      # weight 0.25
    efficiency_rating: float   # weight 0.20
    pattern_coherence: float   # weight 0.20
    threat_signal: float       # weight 0.10

    def weighted_score(self) -> float:
        return (
            self.neural_score      * 0.25 +
            self.behavior_index    * 0.25 +
            self.efficiency_rating * 0.20 +
            self.pattern_coherence * 0.20 +
            self.threat_signal     * 0.10
        )


@dataclass
class AgentReport:
    report_id: str
    wallet_address: str
    agent_id: str
    verdict: EinVerdict
    ein_score: float
    neural_stage: str       # "neural"|"syncing"|"processing"|"dormant"
    metrics: NeuralMetrics
    patterns: list
    timestamp: float
