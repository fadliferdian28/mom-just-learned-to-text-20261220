import os

# The caps are the joke's engine: she has not found the shift key,
# but she has absolutely found the typing indicator.
ENTRY = (
    "THIS IS MOM. I SAW THE THREE DOTS. YOU TYPED, THEN STOPPED. "
    "I WAITED. FINISH YOUR SENTENCE."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    landing = os.path.join(output_dir, "entry.txt")
    with open(landing, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
