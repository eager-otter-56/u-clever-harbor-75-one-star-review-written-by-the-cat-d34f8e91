"""One-Star Review, Written by the Cat — entry writer.

Writes the cat's one-star review of its owner's work-from-home setup to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import stat

ENTRY = (
    "One star. He moved my sunbeam for a standing desk, "
    "so I took the warm laptop. The keyboard is mine now."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    text = ENTRY
    assert 1 <= len(text) <= 130, f"gate: length {len(text)} outside 1-130"
    assert text.strip(), "gate: entry is blank"
    assert "\n" not in text.strip(), "gate: entry must be a single line"

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)

    # Readback: the file on disk must be exactly the reviewed entry.
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "readback mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "mode must be 0644"


if __name__ == "__main__":
    main()
