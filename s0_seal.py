#!/usr/bin/env python3
"""Σ-0 seal: signed SHA-256 manifest over every project file.

  python3 s0_seal.py signer <public_key.pub>   # write s0.allowed_signers
  python3 s0_seal.py manifest                  # write MANIFEST
  ssh-keygen -Y sign -f <private_key> -n sigma0 MANIFEST   # owner signs -> MANIFEST.sig
  python3 s0_seal.py verify [--pin SHA256:...] [--hook]

Pin (trust anchor, checked in this order): --pin, $S0_PIN, ~/.config/sigma0/pin.
"""

from __future__ import annotations

import base64
import hashlib
import os
import subprocess
import sys
from pathlib import Path
from typing import List, Optional, Tuple

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "MANIFEST"
SIG = ROOT / "MANIFEST.sig"
SIGNERS = ROOT / "s0.allowed_signers"
IDENTITY = "sigma0"
NAMESPACE = "sigma0"
PIN_FILE = Path.home() / ".config" / "sigma0" / "pin"

SKIP_FILES = {"MANIFEST", "MANIFEST.sig", ".DS_Store"}
SKIP_DIRS = {".git", "__pycache__"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def walk() -> Tuple[List[str], List[str]]:
    """Return (files, symlinks) as sorted POSIX paths relative to ROOT."""
    files, links = [], []
    for dirpath, dirnames, filenames in os.walk(ROOT, followlinks=False):
        base = Path(dirpath)
        kept = []
        for d in dirnames:
            if d in SKIP_DIRS:
                continue
            if (base / d).is_symlink():
                links.append((base / d).relative_to(ROOT).as_posix())
            else:
                kept.append(d)
        dirnames[:] = kept
        for f in filenames:
            p = base / f
            rel = p.relative_to(ROOT).as_posix()
            if rel in SKIP_FILES or f == ".DS_Store":
                continue
            (links if p.is_symlink() else files).append(rel)
    return sorted(files), sorted(links)


def fingerprint(key_line: str) -> str:
    parts = key_line.split()
    for i, tok in enumerate(parts):
        if tok.startswith(("ssh-", "ecdsa-", "sk-")) and i + 1 < len(parts):
            blob = base64.b64decode(parts[i + 1])
            digest = base64.b64encode(hashlib.sha256(blob).digest()).decode()
            return "SHA256:" + digest.rstrip("=")
    raise ValueError("no public key found")


def read_pin(arg: Optional[str]) -> Tuple[Optional[str], str]:
    if arg:
        return arg.strip(), "--pin"
    if os.environ.get("S0_PIN"):
        return os.environ["S0_PIN"].strip(), "$S0_PIN"
    if PIN_FILE.is_file():
        return PIN_FILE.read_text().strip(), str(PIN_FILE)
    return None, ""


def cmd_signer(pub: str) -> int:
    line = Path(pub).expanduser().read_text().strip().splitlines()[0]
    keytype, b64 = line.split()[:2]
    SIGNERS.write_text(f'{IDENTITY} namespaces="{NAMESPACE}" {keytype} {b64}\n')
    print(f"wrote {SIGNERS.name}  signer={fingerprint(line)}")
    return 0


def cmd_manifest() -> int:
    files, links = walk()
    if links:
        print("refusing: symlinks present: " + ", ".join(links), file=sys.stderr)
        return 1
    if SIGNERS.name not in files:
        print(f"warning: {SIGNERS.name} missing; run `signer` first", file=sys.stderr)
    MANIFEST.write_text("".join(f"{sha256(ROOT / f)}  {f}\n" for f in files))
    print(f"wrote MANIFEST ({len(files)} files); now sign it to produce MANIFEST.sig")
    return 0


def verify(pin_arg: Optional[str]) -> Tuple[str, List[str], Optional[str]]:
    """Return (status, problems, signer_fp). status: OK | FAIL | UNSIGNED."""
    missing = [p.name for p in (SIGNERS, MANIFEST, SIG) if not p.is_file()]
    if missing:
        return "UNSIGNED", ["missing " + ", ".join(missing)], None

    problems: List[str] = []
    signer_fp = fingerprint(SIGNERS.read_text())

    pin, src = read_pin(pin_arg)
    if pin is None:
        problems.append("no pinned fingerprint (set ~/.config/sigma0/pin)")
    elif pin != signer_fp:
        problems.append(f"signer {signer_fp} != pin {pin} from {src}")

    try:
        res = subprocess.run(
            ["ssh-keygen", "-Y", "verify", "-f", str(SIGNERS), "-I", IDENTITY,
             "-n", NAMESPACE, "-s", str(SIG)],
            input=MANIFEST.read_bytes(), capture_output=True, timeout=20,
        )
        if res.returncode != 0:
            problems.append("bad signature: " + res.stderr.decode(errors="replace").strip())
    except (OSError, subprocess.TimeoutExpired) as ex:
        problems.append(f"ssh-keygen failed: {ex}")

    listed = {}
    for n, raw in enumerate(MANIFEST.read_text().splitlines(), 1):
        digest, sep, rel = raw.partition("  ")
        if not sep or len(digest) != 64:
            problems.append(f"MANIFEST line {n} malformed")
            continue
        listed[rel] = digest

    files, links = walk()
    for rel in links:
        problems.append(f"symlink not allowed: {rel}")
    for rel in files:
        if rel not in listed:
            problems.append(f"unlisted file: {rel}")
    for rel, digest in listed.items():
        p = ROOT / rel
        if not p.is_file() or p.is_symlink():
            problems.append(f"missing file: {rel}")
        elif sha256(p) != digest:
            problems.append(f"modified: {rel}")

    return ("FAIL" if problems else "OK"), problems, signer_fp


def cmd_verify(argv: List[str]) -> int:
    hook = "--hook" in argv
    pin = argv[argv.index("--pin") + 1] if "--pin" in argv[:-1] else None
    status, problems, fp = verify(pin)
    head = f"S0-SEAL {status}" + (f" signer={fp}" if fp else "")
    print(head)
    for p in problems:
        print(f"  - {p}")
    if hook:
        return 0
    return {"OK": 0, "FAIL": 1, "UNSIGNED": 2}[status]


def main(argv: List[str]) -> int:
    if len(argv) >= 3 and argv[1] == "signer":
        return cmd_signer(argv[2])
    if len(argv) == 2 and argv[1] == "manifest":
        return cmd_manifest()
    if len(argv) >= 2 and argv[1] == "verify":
        return cmd_verify(argv[2:])
    print(__doc__, file=sys.stderr)
    return 64


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
