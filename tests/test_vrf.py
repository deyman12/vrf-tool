import sys
sys.path.insert(0, "src")
from vrf_tool.vrf import vrf_prove, vrf_verify


def test_prove_verify():
    proof = vrf_prove(999, b"round 7", k=123)
    assert vrf_verify(proof["pub"], b"round 7", proof)
    assert not vrf_verify(proof["pub"], b"round 8", proof)
    again = vrf_prove(999, b"round 7", k=456)
    assert again["output"] == proof["output"]


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
