"""JSON Cleanup entry: write the Node.js solution source to /output/entry.txt."""

from pathlib import Path

PROGRAM = """const fs = require("node:fs");

// Read the whole JSON array from stdin (input is always valid).
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: keep only the first record seen for each id.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Numeric sort (negatives and large safe integers included);
// compare directly instead of subtracting, so precision never flips order.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Exactly the resulting JSON array, every field preserved, nothing else.
process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PROGRAM, encoding="utf-8")


if __name__ == "__main__":
    main()
