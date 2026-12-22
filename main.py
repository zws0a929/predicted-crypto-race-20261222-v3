"""Entrypoint for the predicted-crypto-race-02 sandbox.

make.fun runs this program offline, twice, and compares the
resulting /output/PREDICTED.json byte for byte. The program
therefore does exactly one deterministic thing: it copies
the bind-by-receipt file that ships in this repository to
the output location, preserving its bytes exactly and
setting mode 0644 so the grader can read it. Live trading
happens outside the sandbox, in bot.py, against
https://api.predicted.gg; no key ever enters this repo.
"""

import os
import sys


def find_bind_file():
    """Return the path of PREDICTED.json shipped with the repo.

    The sandbox mounts the repository at /bot and runs this
    file from there, so the directory containing __file__ is
    the authoritative location. The working directory is a
    fallback for local runs.
    """
    beside_me = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json"
    )
    if os.path.isfile(beside_me):
        return beside_me
    in_cwd = os.path.join(os.getcwd(), "PREDICTED.json")
    return in_cwd if os.path.isfile(in_cwd) else beside_me


def emit(source, destination):
    """Copy source to destination verbatim; return byte count.

    We deliberately avoid json.load/json.dump round-tripping:
    re-serialising could reorder keys or change whitespace,
    and the receipt signature is over the order as accepted
    by predicted.gg, so the safest copy is a raw byte copy.
    """
    with open(source, "rb") as handle:
        payload = handle.read()
    if len(payload) < 2 or not payload.lstrip().startswith(b"{"):
        raise ValueError("PREDICTED.json does not look like JSON")
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(payload)
    os.chmod(destination, 0o644)
    return len(payload)


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    destination = args[0] if args else "/output/PREDICTED.json"
    written = emit(find_bind_file(), destination)
    print(f"PREDICTED.json -> {destination} ({written} bytes, 0644)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
