from ..models import AgentSignal

_NEURAL_PATTERNS: dict = {
    "high_activity":         lambda s: s.tx_count_24h >= 100,
    "broad_reach":           lambda s: s.unique_interactions >= 50,
    "compute_heavy":         lambda s: s.compute_units_used >= 500_000,
    "multi_program":         lambda s: s.program_calls >= 20,
    "high_success":          lambda s: s.success_rate >= 0.85,
    "low_fee":               lambda s: s.avg_tx_fee_sol <= 0.002,
    "profitable":            lambda s: s.pnl_24h_sol > 0,
    "diverse_instructions":  lambda s: s.instruction_diversity >= 0.60,
    "token_active":          lambda s: s.token_programs_used >= 5,
    "cross_program":         lambda s: s.cross_program_invocations >= 10,
}


class NeuralAnalyzer:
    def score(self, s: AgentSignal) -> float:
        matched = sum(1 for fn in _NEURAL_PATTERNS.values() if fn(s))
        return float(matched * 10)

    def active_patterns(self, s: AgentSignal) -> list[str]:
        return [name for name, fn in _NEURAL_PATTERNS.items() if fn(s)]

    def neural_flags(self, s: AgentSignal) -> list[str]:
        flags = []
        if s.tx_count_24h < 10:
            flags.append("Low activity — agent may be dormant or dead")
        if s.success_rate < 0.50:
            flags.append("High failure rate — agent logic potentially broken")
        if s.pnl_24h_sol < -1.0:
            flags.append("Significant loss — agent strategy underperforming")
        if s.instruction_diversity < 0.20:
            flags.append("Low instruction diversity — single-purpose or looping agent")
        if s.cross_program_invocations == 0:
            flags.append("No CPI calls — agent not composing with Solana ecosystem")
        return flags
