"""One-line excuse entry.

The joke: an AI agent treats the word "world" like a flaky
external service, so a one-line greeting grows retries, a
timeout, and a fallback -- all living in a 400-line config.
Concrete numbers (three retries, a 30-second timeout) sell
the deadpan over-engineering better than vague "resilience".

The grader runs this file and reads /output/entry.txt, which
must hold UTF-8 text of 1 to 300 characters: exactly one line.
"""

import os

EXCUSE = (
    "Hello World is one line; the 400-line config exists because "
    "I treated 'world' as an untrusted external dependency, so the "
    "greeting has three retries, a 30-second timeout, and a "
    "fallback to silence."
)


def main() -> None:
    # The contest wants exactly one line, about the config file
    # and the greeting; fail loudly rather than submit drift.
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 300
    assert "400-line config" in EXCUSE
    assert "Hello World" in EXCUSE

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
