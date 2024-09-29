from ..models import AgentSignal


class BehaviorAnalyzer:
    def score(self, s: AgentSignal) -> float:
        score = 0.0

        # Interaction breadth (0-30)
        interaction_ratio = min(s.unique_interactions / max(s.tx_count_24h, 1), 1.0)
        score += interaction_ratio * 30

        # Program diversity (0-30)
        prog_score = min(s.program_calls / 30, 1.0)
        score += prog_score * 30

        # CPI utilization (0-25)
        cpi_score = min(s.cross_program_invocations / 20, 1.0)
        score += cpi_score * 25

        # Instruction entropy (0-15)
        score += s.instruction_diversity * 15

        return min(round(score, 2), 100.0)

    def behavior_flags(self, s: AgentSignal) -> list[str]:
        flags = []
        if s.unique_interactions < 5:
            flags.append("Narrow interaction pattern — limited agent autonomy")
        if s.program_calls < 5:
            flags.append("Few program calls — low behavioral complexity")
        if s.instruction_diversity < 0.30:
            flags.append("Repetitive instructions — likely a bot loop, not an agent")
        return flags
