"""VRF Tool CLI."""
import argparse
import getpass
import json
import secrets
import sys

from vrf_tool.crypto_shim import N, P, point_mul
from vrf_tool.vrf import vrf_prove, vrf_verify

def enc_point(point):
    x, y = point
    return (bytes([2 | (y & 1)]) +
            x.to_bytes(32, "big")).hex()


def dec_point(text):
    raw = bytes.fromhex(text)
    x = int.from_bytes(raw[1:], "big")
    y = pow((pow(x, 3, P) + 7) % P, (P + 1) // 4, P)
    if (y & 1) != (raw[0] & 1):
        y = P - y
    return x, y


def main(argv=None):
    parser = argparse.ArgumentParser(prog="vrf-tool")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prove")
    p.add_argument("message")
    v = sub.add_parser("verify")
    v.add_argument("message")
    v.add_argument("proof_json")
    args = parser.parse_args(argv)
    if args.cmd == "prove":
        secret = int(getpass.getpass(
            "Secret (hex, hidden): "), 16)
        proof = vrf_prove(secret, args.message.encode(),
                          k=secrets.randbelow(N - 1) + 1)
        print(json.dumps({
            "pubkey": enc_point(proof["pub"]),
            "gamma": enc_point(proof["gamma"]),
            "e": format(proof["e"], "064x"),
            "response": format(proof["response"], "064x"),
            "output": proof["output"].hex(),
        }, indent=2))
        return 0
    data = json.loads(args.proof_json)
    proof = {"gamma": dec_point(data["gamma"]),
             "e": int(data["e"], 16),
             "response": int(data["response"], 16),
             "output": bytes.fromhex(data["output"])}
    ok = vrf_verify(dec_point(data["pubkey"]),
                    args.message.encode(), proof)
    print("valid" if ok else "INVALID")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
