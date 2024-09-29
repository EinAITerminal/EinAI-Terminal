from ..models import AgentSignal


class EfficiencyAnalyzer:
    def score(self, s: AgentSignal) -> float:
        score = 0.0

        # Success rate (0-40)
        score += s.success_rate * 40

        # Fee efficiency (0-25): lower avg fee = more efficient
        fee_score = max(0.0, 1.0 - (s.avg_tx_fee_sol / 0.01))
        score += fee_score * 25

        # Compute efficiency (0-20): high compute with high success is good
        if s.compute_units_used > 0 and s.success_rate >= 0.80:
            compute_score = min(s.compute_units_used / 1_000_000, 1.0)
            score += compute_score * 20

        # PnL contribution (0-15)
        if s.pnl_24h_sol > 0:
            pnl_score = min(s.pnl_24h_sol / 10.0, 1.0)
            score += pnl_score * 15

        return min(round(score, 2), 100.0)

    def efficiency_flags(self, s: AgentSignal) -> list[str]:
        flags = []
        if s.success_rate < 0.60:
            flags.append("Success rate below 60% — inefficient execution")
        if s.avg_tx_fee_sol > 0.005:
            flags.append("High average fee — agent overpaying for compute")
        if s.pnl_24h_sol < 0 and s.tx_count_24h > 50:
            flags.append("Active but unprofitable — strategy review needed")
        return flags
