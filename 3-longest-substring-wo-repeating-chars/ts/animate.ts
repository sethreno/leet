const DELAY_MS = 600;
const s = "abcabcbb";

const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));

function box(text: string, width: number) {
  const padded = text.padEnd(width);
  return `[ ${padded} ]`;
}

function render(
  s: string,
  left: number,
  right: number,
  lastSeen: Map<string, number>,
  max: number,
  moved: boolean
) {
  const W = 60;
  const line = (txt: string) => txt;

  const chars = s.split("");

  // Row: indices
  const idxRow = chars.map((_, i) => String(i).padStart(2)).join(" ");

  // Row: characters with window highlight
  const charRow = chars
    .map((c, i) => {
      if (i === right) return `\x1b[1;32m ${c}\x1b[0m`; // green = right pointer
      if (i >= left && i < right) return `\x1b[36m ${c}\x1b[0m`; // cyan = inside window
      return ` ${c}`;
    })
    .join(" ");

  // Row: pointer labels
  const ptrRow = chars
    .map((_, i) => {
      if (i === left && i === right) return " B";
      if (i === left) return " L";
      if (i === right) return " R";
      return "  ";
    })
    .join(" ");

  // lastSeen map
  const mapEntries = [...lastSeen.entries()]
    .map(([k, v]) => `'${k}':${v}`)
    .join("  ");

  const windowStr = s.slice(left, right + 1);
  const duplicate = moved ? " \x1b[33m<-- duplicate! sliding left\x1b[0m" : "";

  const lines = [
    "",
    "  Longest Substring Without Repeating Characters",
    "  " + "─".repeat(W),
    "",
    `  string : "${s}"`,
    "",
    `  idx  : ${idxRow}`,
    `  chars: ${charRow}`,
    `  ptrs : ${ptrRow}`,
    "",
    `  \x1b[36mL\x1b[0m = left   \x1b[32mR\x1b[0m = right (current)`,
    "",
    `  window  : "\x1b[36m${windowStr}\x1b[0m"  (len ${right - left + 1})${duplicate}`,
    `  max     : \x1b[1;35m${max}\x1b[0m`,
    "",
    `  lastSeen: { ${mapEntries} }`,
    "",
    "  " + "─".repeat(W),
  ];

  // Move cursor to top-left and clear
  process.stdout.write("\x1b[H\x1b[J");
  process.stdout.write(lines.map(line).join("\n") + "\n");
}

async function animate() {
  const lastSeen = new Map<string, number>();
  let left = 0;
  let max = 0;

  // Hide cursor
  process.stdout.write("\x1b[?25l");

  for (let right = 0; right < s.length; right++) {
    const ch = s[right];
    const moved = lastSeen.has(ch) && lastSeen.get(ch)! >= left;

    if (moved) {
      // Show state before moving left, highlighting the duplicate
      render(s, left, right, lastSeen, max, true);
      await sleep(DELAY_MS * 1.5);
      left = lastSeen.get(ch)! + 1;
    }

    lastSeen.set(ch, right);
    max = Math.max(max, right - left + 1);
    render(s, left, right, lastSeen, max, false);
    await sleep(DELAY_MS);
  }

  // Final state
  process.stdout.write("\x1b[H\x1b[J");
  const finalLines = [
    "",
    "  Longest Substring Without Repeating Characters",
    "  " + "─".repeat(60),
    "",
    `  string : "${s}"`,
    "",
    `  Done! Longest substring length: \x1b[1;35m${max}\x1b[0m`,
    "",
    `  (e.g. "abc", "bca", or "cab" — all length ${max})`,
    "",
    "  " + "─".repeat(60),
    "",
  ];
  process.stdout.write(finalLines.join("\n") + "\n");

  // Restore cursor
  process.stdout.write("\x1b[?25h");
}

animate();
