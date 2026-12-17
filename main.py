"""Write the JSON cleanup program (the judged entry text) to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """// JSON cleanup: keep the first record for each id, sort by numeric id.
const { readFileSync } = require("node:fs");

const records = JSON.parse(readFileSync(0, "utf8"));

// One pass: the first record seen for an id wins; later duplicates
// are dropped. Original objects are kept untouched, so every field
// is preserved exactly as parsed.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly instead of subtracting, so negatives and
// large safe integers order numerically with no overflow risk.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(sorted));
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

# Program text verified under the 1000-character gate.
# First record per id wins; later duplicates are dropped.
