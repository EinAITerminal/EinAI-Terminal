import hashlib
import time

from .models import AgentSignal, AgentReport, EinVerdict, NeuralMetrics
from .analyzers import NeuralAnalyzer, BehaviorAnalyzer, EfficiencyAnalyzer
from .agents import PatternAgent, ThreatAgent


class EinEngine:
    def __init__(self):
        self._neural     = NeuralAnalyzer()
        self._behavior   = BehaviorAnalyzer()
        self._efficiency = EfficiencyAnalyzer()
        self._pattern    = PatternAgent()
        self._threat     = ThreatAgent()

    def evaluate(self, s: AgentSignal) -> AgentReport:
        neural_score      = self._neural.score(s)
        behavior_index    = self._behavior.score(s)
        efficiency_rating = self._efficiency.score(s)
        pattern_coherence = self._pattern.score(s)
        threat_signal     = self._threat.score(s)

        metrics = NeuralMetrics(
            neural_score      = neural_score,
            behavior_index    = behavior_index,
            efficiency_rating = efficiency_rating,
            pattern_coherence = pattern_coherence,
            threat_signal     = threat_signal,
        )
        ein_score = round(metrics.weighted_score(), 2)

        return AgentReport(
            report_id      = self._report_id(s.wallet_address),
            wallet_address = s.wallet_address,
            agent_id       = s.agent_id,
            verdict        = self._verdict(ein_score),
            ein_score      = ein_score,
            neural_stage   = self._neural_stage(ein_score, s),
            metrics        = metrics,
            patterns       = self._neural.active_patterns(s),
            timestamp      = time.time(),
        )

    def evaluate_batch(self, signals: list[AgentSignal]) -> list[AgentReport]:
        return [self.evaluate(s) for s in signals]

    @staticmethod
    def _report_id(wallet: str) -> str:
        return hashlib.sha256(wallet.encode()).hexdigest()[:8].upper()

    @staticmethod
    def _verdict(score: float) -> EinVerdict:
        if score >= 90: return EinVerdict.NEURAL
        if score >= 75: return EinVerdict.SYNC
        if score >= 60: return EinVerdict.ACTIVE
        if score >= 40: return EinVerdict.IDLE
        if score >= 20: return EinVerdict.DRIFT
        return EinVerdict.VOID

    @staticmethod
    def _neural_stage(score: float, s: AgentSignal) -> str:
        if s.tx_count_24h < 5:
            return "dormant"
        if score >= 75:
            return "neural"
        if score >= 50:
            return "syncing"
        if score >= 30:
            return "processing"
        return "dormant"
