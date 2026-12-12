# VRF Tool

A verifiable random function: the key holder produces deterministic pseudorandom output for a message plus a proof anyone can verify, without being able to grind for a favorable result.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/vrf-tool.git
```

## Usage

```bash
vrf-tool prove "lottery round 7"
vrf-tool verify "lottery round 7" '<proof json>'
```

## Notes

- Same key and message always give the same output; different messages are unlinkable without the proof.
- ECVRF-style construction with a Chaum-Pedersen equality proof.

## License

MIT
