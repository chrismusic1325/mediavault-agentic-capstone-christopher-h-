"""Deliberately failing evidence-only unit test. Never merge this branch."""


def test_required_evaluation_gate_rejects_deliberate_failure():
    """Prove the required Evaluation Gate surfaces an actual pytest failure."""
    assert 1 == 2, "Intentional offline negative gate proof; this test must fail"
