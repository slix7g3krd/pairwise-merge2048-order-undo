import pytest
import game.merge2048 as mod

CASES = [
    ("merge2048_single_merge_flag", (1,)),
    ("merge2048_spawn_after_commit", (1,)),
    ("merge2048_input_queue", (1,)),
    ("merge2048_undo_snapshot", (1,)),
    ("merge2048_deadlock_gate", (1,)),
    ("merge2048_rng_sequence", (1,)),
    ("load_merge2048", (1,)),
    ("slide_board", (1,)),
    ("spawn_tile", (1,)),
    ("present_merge2048", (1,)),
    ("validate_merge2048", (1,)),
    ("metrics_merge2048", (1,)),
    ("audit_merge2048", (1,)),
    ("fallback_merge2048", (1,)),
    ("determinism_merge2048", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
