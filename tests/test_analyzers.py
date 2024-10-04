import pytest
from einai.models import AgentSignal
from einai.analyzers.neural_analyzer import NeuralAnalyzer, _NEURAL_PATTERNS
from einai.analyzers.behavior_analyzer import BehaviorAnalyzer
from einai.analyzers.efficiency_analyzer import EfficiencyAnalyzer


def sig(**kw) -> AgentSignal:
    d = dict(
        wallet_address="EinWallet1111111111111111111111111111111111",
        agent_id="ein-001",
        tx_count_24h=150, unique_interactions=70,
        compute_units_used=600_000, program_calls=25,
        success_rate=0.90, avg_tx_fee_sol=0.0015,
        pnl_24h_sol=2.5, instruction_diversity=0.75,
        token_programs_used=8, cross_program_invocations=15,
    )
    d.update(kw)
    return AgentSignal(**d)


class TestNeuralAnalyzer:
    def setup_method(self): self.a = NeuralAnalyzer()

    def test_returns_float(self):        assert isinstance(self.a.score(sig()), float)
    def test_range(self):                assert 0.0 <= self.a.score(sig()) <= 100.0
    def test_10_patterns(self):          assert len(_NEURAL_PATTERNS) == 10

    def test_all_match(self):
        s = self.a.score(sig())
        assert s == 100.0

    def test_none_match(self):
        s = self.a.score(sig(
            tx_count_24h=5, unique_interactions=3,
            compute_units_used=10_000, program_calls=2,
            success_rate=0.30, avg_tx_fee_sol=0.05,
            pnl_24h_sol=-5.0, instruction_diversity=0.10,
            token_programs_used=1, cross_program_invocations=0,
        ))
        assert s == 0.0

    def test_partial_high_activity_only(self):
        s = self.a.score(sig(
            tx_count_24h=200,
            unique_interactions=3,
            compute_units_used=10_000, program_calls=2,
            success_rate=0.30, avg_tx_fee_sol=0.05,
            pnl_24h_sol=-5.0, instruction_diversity=0.10,
            token_programs_used=1, cross_program_invocations=0,
        ))
        assert s == 10.0

    def test_active_patterns_list(self):   assert isinstance(self.a.active_patterns(sig()), list)
    def test_active_patterns_nonempty(self): assert len(self.a.active_patterns(sig())) > 0

    def test_high_activity_signal(self):
        assert "high_activity" in self.a.active_patterns(sig(tx_count_24h=200))

    def test_no_high_activity(self):
        assert "high_activity" not in self.a.active_patterns(sig(tx_count_24h=5))

    def test_flags_bad_agent(self):
        flags = self.a.neural_flags(sig(
            tx_count_24h=2, success_rate=0.30,
            pnl_24h_sol=-5.0, instruction_diversity=0.05,
            cross_program_invocations=0,
        ))
        assert len(flags) > 0

    def test_flags_clean_empty(self):
        flags = self.a.neural_flags(sig(
            tx_count_24h=150, success_rate=0.90,
            pnl_24h_sol=2.5, instruction_diversity=0.75,
            cross_program_invocations=15,
        ))
        assert len(flags) == 0

    def test_profitable_pattern(self):
        assert "profitable" in self.a.active_patterns(sig(pnl_24h_sol=0.01))

    def test_not_profitable_pattern(self):
        assert "profitable" not in self.a.active_patterns(sig(pnl_24h_sol=-1.0))

    def test_cross_program_pattern(self):
        assert "cross_program" in self.a.active_patterns(sig(cross_program_invocations=10))

    def test_no_cross_program(self):
        assert "cross_program" not in self.a.active_patterns(sig(cross_program_invocations=5))


class TestBehaviorAnalyzer:
    def setup_method(self): self.a = BehaviorAnalyzer()

    def test_returns_float(self):        assert isinstance(self.a.score(sig()), float)
    def test_range(self):                assert 0.0 <= self.a.score(sig()) <= 100.0

    def test_high_interactions_boosts(self):
        low  = self.a.score(sig(unique_interactions=5, tx_count_24h=100))
        high = self.a.score(sig(unique_interactions=100, tx_count_24h=100))
        assert high > low

    def test_high_programs_boosts(self):
        low  = self.a.score(sig(program_calls=2))
        high = self.a.score(sig(program_calls=30))
        assert high > low

    def test_high_cpi_boosts(self):
        low  = self.a.score(sig(cross_program_invocations=0))
        high = self.a.score(sig(cross_program_invocations=20))
        assert high > low

    def test_high_diversity_boosts(self):
        low  = self.a.score(sig(instruction_diversity=0.10))
        high = self.a.score(sig(instruction_diversity=0.90))
        assert high > low

    def test_flags_narrow_interactions(self):
        flags = self.a.behavior_flags(sig(unique_interactions=2))
        assert any("interaction" in f.lower() or "narrow" in f.lower() for f in flags)

    def test_flags_few_programs(self):
        flags = self.a.behavior_flags(sig(program_calls=1))
        assert any("program" in f.lower() for f in flags)

    def test_flags_clean_empty(self):
        flags = self.a.behavior_flags(sig(
            unique_interactions=70, program_calls=25, instruction_diversity=0.80
        ))
        assert len(flags) == 0


class TestEfficiencyAnalyzer:
    def setup_method(self): self.a = EfficiencyAnalyzer()

    def test_returns_float(self):        assert isinstance(self.a.score(sig()), float)
    def test_range(self):                assert 0.0 <= self.a.score(sig()) <= 100.0

    def test_high_success_boosts(self):
        low  = self.a.score(sig(success_rate=0.20))
        high = self.a.score(sig(success_rate=0.98))
        assert high > low

    def test_low_fee_boosts(self):
        low  = self.a.score(sig(avg_tx_fee_sol=0.009))
        high = self.a.score(sig(avg_tx_fee_sol=0.0005))
        assert high > low

    def test_positive_pnl_boosts(self):
        low  = self.a.score(sig(pnl_24h_sol=-1.0))
        high = self.a.score(sig(pnl_24h_sol=8.0))
        assert high > low

    def test_flags_low_success(self):
        flags = self.a.efficiency_flags(sig(success_rate=0.40))
        assert any("success" in f.lower() or "60%" in f for f in flags)

    def test_flags_high_fee(self):
        flags = self.a.efficiency_flags(sig(avg_tx_fee_sol=0.01))
        assert any("fee" in f.lower() for f in flags)

    def test_flags_active_unprofitable(self):
        flags = self.a.efficiency_flags(sig(pnl_24h_sol=-2.0, tx_count_24h=100))
        assert any("unprofitable" in f.lower() or "strategy" in f.lower() for f in flags)

    def test_flags_clean_empty(self):
        flags = self.a.efficiency_flags(sig(
            success_rate=0.92, avg_tx_fee_sol=0.001,
            pnl_24h_sol=3.0, tx_count_24h=150,
        ))
        assert len(flags) == 0
