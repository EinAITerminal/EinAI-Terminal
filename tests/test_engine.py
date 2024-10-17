import pytest
from einai.engine import EinEngine
from einai.models import AgentSignal, AgentReport, EinVerdict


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


class TestEinEngine:
    def setup_method(self): self.e = EinEngine()

    def test_evaluate_returns_report(self):   assert isinstance(self.e.evaluate(sig()), AgentReport)
    def test_report_has_verdict(self):         assert isinstance(self.e.evaluate(sig()).verdict, EinVerdict)
    def test_score_float(self):                assert isinstance(self.e.evaluate(sig()).ein_score, float)
    def test_score_range(self):                s = self.e.evaluate(sig()).ein_score; assert 0.0 <= s <= 100.0
    def test_report_id_not_empty(self):        assert len(self.e.evaluate(sig()).report_id) > 0
    def test_patterns_list(self):              assert isinstance(self.e.evaluate(sig()).patterns, list)
    def test_neural_stage_str(self):           assert isinstance(self.e.evaluate(sig()).neural_stage, str)

    def test_strong_agent_neural(self):
        r = self.e.evaluate(sig())
        assert r.verdict in (EinVerdict.NEURAL, EinVerdict.SYNC)

    def test_weak_agent_low_verdict(self):
        r = self.e.evaluate(sig(
            tx_count_24h=3, unique_interactions=1,
            compute_units_used=1000, program_calls=1,
            success_rate=0.20, avg_tx_fee_sol=0.05,
            pnl_24h_sol=-8.0, instruction_diversity=0.05,
            token_programs_used=0, cross_program_invocations=0,
        ))
        assert r.verdict in (EinVerdict.DRIFT, EinVerdict.VOID)

    def test_metrics_populated(self):
        r = self.e.evaluate(sig())
        assert r.metrics.neural_score >= 0
        assert r.metrics.behavior_index >= 0
        assert r.metrics.efficiency_rating >= 0
        assert r.metrics.pattern_coherence >= 0
        assert r.metrics.threat_signal >= 0

    def test_report_id_deterministic(self):
        r1 = self.e.evaluate(sig())
        r2 = self.e.evaluate(sig())
        assert r1.report_id == r2.report_id

    def test_different_wallet_different_id(self):
        r1 = self.e.evaluate(sig(wallet_address="WalletAAAA"))
        r2 = self.e.evaluate(sig(wallet_address="WalletBBBB"))
        assert r1.report_id != r2.report_id

    def test_batch_returns_list(self):
        results = self.e.evaluate_batch([sig(), sig(wallet_address="WalletXXX")])
        assert isinstance(results, list)
        assert len(results) == 2

    def test_batch_all_reports(self):
        results = self.e.evaluate_batch([sig() for _ in range(5)])
        assert all(isinstance(r, AgentReport) for r in results)

    def test_wallet_address_preserved(self):
        r = self.e.evaluate(sig(wallet_address="TestWallet42"))
        assert r.wallet_address == "TestWallet42"

    def test_agent_id_preserved(self):
        r = self.e.evaluate(sig(agent_id="ein-custom-007"))
        assert r.agent_id == "ein-custom-007"

    def test_timestamp_recent(self):
        import time
        r = self.e.evaluate(sig())
        assert abs(r.timestamp - time.time()) < 5

    def test_dormant_stage_low_tx(self):
        r = self.e.evaluate(sig(tx_count_24h=1))
        assert r.neural_stage == "dormant"

    def test_neural_stage_active_high(self):
        r = self.e.evaluate(sig())
        assert r.neural_stage in ("neural", "syncing", "processing")

    def test_score_higher_for_better_agent(self):
        good = self.e.evaluate(sig()).ein_score
        bad  = self.e.evaluate(sig(
            success_rate=0.10, pnl_24h_sol=-5.0,
            instruction_diversity=0.05, tx_count_24h=5,
        )).ein_score
        assert good > bad

    def test_patterns_match_expected(self):
        r = self.e.evaluate(sig(tx_count_24h=200))
        assert "high_activity" in r.patterns

    def test_empty_patterns_weak_agent(self):
        r = self.e.evaluate(sig(
            tx_count_24h=5, unique_interactions=2,
            compute_units_used=5000, program_calls=1,
            success_rate=0.30, avg_tx_fee_sol=0.05,
            pnl_24h_sol=-3.0, instruction_diversity=0.05,
            token_programs_used=0, cross_program_invocations=0,
        ))
        assert len(r.patterns) == 0

    def test_verdict_void_at_zero(self):
        assert EinEngine._verdict(0.0) == EinVerdict.VOID

    def test_verdict_neural_at_max(self):
        assert EinEngine._verdict(100.0) == EinVerdict.NEURAL
