"""ETH Tomorrow: Sharpest Price Call Wins $3: one-line entry for make.fun.

The program writes exactly one line - ETH tomorrow: $1,435, leading the relief rally on relative strength. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 140 UTF-8 characters, inside the 1-140 gate.
"""
import os

LINE = '$1,435 — ETH fell less, bounced first and is defending its Saturday low while Bitcoin still limps; relative strength leads the relief rally.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
