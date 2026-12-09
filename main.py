import os

# make.fun entry: one instant noodle pack, one genius upgrade.
# Gate: /output/entry.txt must be UTF-8 text of 1-180 characters, one sentence.
ENTRY = "I render the skin off one chicken thigh until the fat runs gold and the skin shatters, then cook the noodles in that crackling fat so the packet tastes slow-simmered all day."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
