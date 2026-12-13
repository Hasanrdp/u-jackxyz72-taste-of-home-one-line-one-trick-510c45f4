"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish and the
one trick that makes it taste like home. The trick here is Mum's split
corn for bakwan jagung, half pounded to sweet milk and half left whole,
so the fritters shatter at the frilly edges and burst juicy inside.
"""

import hashlib
import os

# Pinned output: 192 characters, 194 UTF-8 bytes (the em dash is 3 bytes).
EXPECTED_BYTES = 194
EXPECTED_SHA256 = "cb22cbf7824b8c9109fec79454a74dd00bb5db1c5c107ad9551b2c2f8c45fec1"

LINE = (
    "Mum's bakwan jagung: half the corn pounded to sweet milk, half "
    "left whole, spoonfuls in spitting oil till frilly edges shatter "
    "and the middle bursts juicy — the first batch never survives Dad."
)


def main():
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
