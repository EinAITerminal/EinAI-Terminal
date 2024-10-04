import hashlib
import pytest
from einai.engine import EinEngine
from einai.models import AgentSignal, EinVerdict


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


class TestReportId:
    def test_report_id_8_chars(self):
        rid = EinEngine._report_id("EinWalletXXXX")
        assert len(rid) == 8

    def test_report_id_uppercase(self):
        rid = EinEngine._report_id("EinWalletXXXX")
        assert rid == rid.upper()

    def test_report_id_deterministic(self):
        assert EinEngine._report_id("abc") == EinEngine._report_id("abc")

    def test_report_id_unique(self):
        assert EinEngine._report_id("wallet_a") != EinEngine._report_id("wallet_b")

    def test_report_id_sha256(self):
        expected = hashlib.sha256(b"test").hexdigest()[:8].upper()
        assert EinEngine._report_id("test") == expected


class TestVerdictMapping:
    def test_neural_at_90(self):    assert EinEngine._verdict(90.0)  == EinVerdict.NEURAL
    def test_neural_at_100(self):   assert EinEngine._verdict(100.0) == EinVerdict.NEURAL
    def test_sync_at_75(self):      assert EinEngine._verdict(75.0)  == EinVerdict.SYNC
    def test_sync_at_89(self):      assert EinEngine._verdict(89.9)  == EinVerdict.SYNC
    def test_active_at_60(self):    assert EinEngine._verdict(60.0)  == EinVerdict.ACTIVE
    def test_idle_at_40(self):      assert EinEngine._verdict(40.0)  == EinVerdict.IDLE
    def test_drift_at_20(self):     assert EinEngine._verdict(20.0)  == EinVerdict.DRIFT
    def test_void_at_0(self):       assert EinEngine._verdict(0.0)   == EinVerdict.VOID
    def test_void_at_19(self):      assert EinEngine._verdict(19.9)  == EinVerdict.VOID


class TestNeuralStage:
    def test_dormant_low_tx(self):
        stage = EinEngine._neural_stage(80.0, sig(tx_count_24h=2))
        assert stage == "dormant"

    def test_neural_high_score(self):
        stage = EinEngine._neural_stage(80.0, sig(tx_count_24h=100))
        assert stage == "neural"

    def test_syncing_mid_score(self):
        stage = EinEngine._neural_stage(60.0, sig(tx_count_24h=100))
        assert stage == "syncing"

    def test_processing_low_score(self):
        stage = EinEngine._neural_stage(35.0, sig(tx_count_24h=50))
        assert stage == "processing"

    def test_dormant_very_low(self):
        stage = EinEngine._neural_stage(10.0, sig(tx_count_24h=50))
        assert stage == "dormant"
