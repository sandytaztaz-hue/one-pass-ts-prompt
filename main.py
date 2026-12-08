#!/usr/bin/env python3
"""One-pass TypeScript prompt formula.

A small program that writes out a reusable prompt formula: the text a
developer pastes to an AI coding agent to produce a clean, zero-bug
TypeScript app in a single pass.

Run it (program/v1 harness entrypoint):

    python3 main.py

It writes the formula to /output/entry.txt (falling back to ./output/
when /output is not writable, e.g. a local run outside the sandbox).
"""

import os

FORMULA = """ROLE: senior staff TypeScript engineer. Build [APP] ([STACK]) in one pass: [FEATURES]. HARD RULES: strict mode on; no any, no as on untrusted data, no @ts-ignore, @ts-expect-error or ! assertions; every function fully typed including returns; exhaustive switches; one module per concern; errors as typed Result/union types, never thrown strings; every async call guarded; failures named, logged and recoverable. TESTS: one test per public function, one unhappy path per feature. VERIFY - non-negotiable: tsc --noEmit, eslint --max-warnings 0 and npm test all green, or it is not done; never weaken a rule to pass a gate. PROOF: paste all three outputs, list files changed, and state how each feature was tested. If a gate fails, fix and re-run - never ship red. Decide ambiguities yourself; list assumptions in PROOF. VARIANTS: LEAN (skip tests, keep gates) for scripts under 200 lines; STRICT (add property tests) for money or health data."""


def build_output(out_dir):
    """Write FORMULA to out_dir/entry.txt; return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORMULA)
    return path


def main():
    try:
        build_output("/output")
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        build_output(os.path.join(here, "output"))


if __name__ == "__main__":
    main()
