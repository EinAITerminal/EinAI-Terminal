from ..models import AgentSignal


class ThreatAgent:
    def score(self, s: AgentSignal) -> float:
        score = 100.0

        # Penalize low success rate
        if s.success_rate < 0.70:
            score -= (0.70 - s.success_rate) * 80

        # Penalize high fees (potential griefing or MEV abuse)
        if s.avg_tx_fee_sol > 0.005:
            score -= min((s.avg_tx_fee_sol - 0.005) / 0.01, 1.0) * 30

        # Penalize heavy losses
        if s.pnl_24h_sol < -2.0:
            score -= min(abs(s.pnl_24h_sol) / 10, 1.0) * 30

        # Penalize zero diversity (bot-like, potential spammer)
        if s.instruction_diversity < 0.10:
            score -= 20

        return max(round(score, 2), 0.0)

    def threat_flags(self, s: AgentSignal) -> list[str]:
        flags = []
        if s.avg_tx_fee_sol > 0.008:
            flags.append("Unusually high fees — potential MEV or priority abuse")
        if s.success_rate < 0.40:
            flags.append("Critical failure rate — agent is spamming failed transactions")
        if s.instruction_diversity < 0.10 and s.tx_count_24h > 200:
            flags.append("High volume + zero diversity — likely a spam bot, not an agent")
        return flags
