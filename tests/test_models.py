import pytest
from einai.models import AgentSignal, NeuralMetrics, AgentReport, EinVerdict


def make_signal(**kw) -> AgentSignal:
    d = dict(
        wallet_address="EinWallet1111111111111111111111111111111111",
        agent_id="ein-001",
        tx_count_24h=150,
        unique_interactions=70,
        compute_units_used=600_000,
        program_calls=25,
        success_rate=0.90,
        avg_tx_fee_sol=0.0015,
        pnl_24h_sol=2.5,
        instruction_diversity=0.75,
        token_programs_used=8,
        cross_program_invocations=15,
    )
    d.update(kw)
    return AgentSignal(**d)


def make_metrics(**kw) -> NeuralMetrics:
    d = dict(
        neural_score=80.0,
        behavior_index=75.0,
        efficiency_rating=70.0,
        pattern_coherence=65.0,
        threat_signal=90.0,
    )
    d.update(kw)
    return NeuralMetrics(**d)


class TestAgentSignal:
    def test_instantiation(self):          assert make_signal() is not None
    def test_wallet_address(self):         assert make_signal().wallet_address.startswith("Ein")
    def test_tx_count_positive(self):      assert make_signal().tx_count_24h > 0
    def test_success_rate_range(self):     assert 0.0 <= make_signal().success_rate <= 1.0
    def test_diversity_range(self):        assert 0.0 <= make_signal().instruction_diversity <= 1.0
    def test_fee_positive(self):           assert make_signal().avg_tx_fee_sol > 0
    def test_agent_id(self):               assert make_signal().agent_id == "ein-001"
    def test_pnl_can_be_negative(self):    assert make_signal(pnl_24h_sol=-1.0).pnl_24h_sol < 0
    def test_compute_units(self):          assert make_signal().compute_units_used > 0
    def test_token_programs(self):         assert make_signal().token_programs_used >= 0
    def test_cpi(self):                    assert make_signal().cross_program_invocations >= 0
    def test_program_calls(self):          assert make_signal().program_calls > 0


class TestNeuralMetrics:
    def test_instantiation(self):          assert make_metrics() is not None
    def test_weighted_score_float(self):   assert isinstance(make_metrics().weighted_score(), float)
    def test_weighted_range(self):         s = make_metrics().weighted_score(); assert 0.0 <= s <= 100.0

    def test_weighted_formula(self):
        m = make_metrics(
            neural_score=100.0, behavior_index=100.0,
            efficiency_rating=100.0, pattern_coherence=100.0,
            threat_signal=100.0,
        )
        assert m.weighted_score() == pytest.approx(100.0)

    def test_weighted_zero(self):
        m = make_metrics(
            neural_score=0.0, behavior_index=0.0,
            efficiency_rating=0.0, pattern_coherence=0.0,
            threat_signal=0.0,
        )
        assert m.weighted_score() == pytest.approx(0.0)

    def test_weights_sum(self):
        weights = [0.25, 0.25, 0.20, 0.20, 0.10]
        assert sum(weights) == pytest.approx(1.0)

    def test_neural_dominance(self):
        high = make_metrics(neural_score=100.0, behavior_index=0.0,
                            efficiency_rating=0.0, pattern_coherence=0.0,
                            threat_signal=0.0).weighted_score()
        assert high == pytest.approx(25.0)

    def test_behavior_dominance(self):
        high = make_metrics(neural_score=0.0, behavior_index=100.0,
                            efficiency_rating=0.0, pattern_coherence=0.0,
                            threat_signal=0.0).weighted_score()
        assert high == pytest.approx(25.0)


class TestEinVerdict:
    def test_all_verdicts(self):
        for v in ["NEURAL", "SYNC", "ACTIVE", "IDLE", "DRIFT", "VOID"]:
            assert EinVerdict(v).value == v

    def test_str_enum(self):               assert isinstance(EinVerdict.NEURAL, str)
    def test_neural_value(self):           assert EinVerdict.NEURAL == "NEURAL"
    def test_void_value(self):             assert EinVerdict.VOID == "VOID"
    def test_count(self):                  assert len(EinVerdict) == 6


class TestAgentReport:
    def test_instantiation(self):
        import time
        r = AgentReport(
            report_id="ABCD1234",
            wallet_address="EinW111",
            agent_id="ein-001",
            verdict=EinVerdict.NEURAL,
            ein_score=93.5,
            neural_stage="neural",
            metrics=make_metrics(),
            patterns=["high_activity", "broad_reach"],
            timestamp=time.time(),
        )
        assert r.verdict == EinVerdict.NEURAL
        assert r.ein_score == 93.5
        assert len(r.patterns) == 2
