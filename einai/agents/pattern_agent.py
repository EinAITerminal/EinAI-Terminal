from ..models import AgentSignal


class PatternAgent:
    def score(self, s: AgentSignal) -> float:
        score = 0.0

        # Token ecosystem engagement (0-40)
        token_score = min(s.token_programs_used / 10, 1.0)
        score += token_score * 40

        # Instruction diversity (0-35)
        score += s.instruction_diversity * 35

        # Activity volume (0-25)
        activity_score = min(s.tx_count_24h / 200, 1.0)
        score += activity_score * 25

        return min(round(score, 2), 100.0)

    def coherence_flags(self, s: AgentSignal) -> list[str]:
        flags = []
        if s.token_programs_used == 0:
            flags.append("No token program interaction — agent not engaging with SPL tokens")
        if s.instruction_diversity < 0.25:
            flags.append("Pattern incoherence — agent behavior is non-diverse")
        return flags
