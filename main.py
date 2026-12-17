import os

TEXT = (
    "Out of office: While my human is on vacation, I have converted the "
    "office into a sunbeam with a keyboard in it. I will reply when the "
    "sun moves, a box opens, or dinner is mentioned."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
