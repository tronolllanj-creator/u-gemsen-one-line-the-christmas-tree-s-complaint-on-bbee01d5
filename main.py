# grader entrypoint
import os

TEXT = "I stood in this suffocating living room holding your thirty heirloom ornaments until my boughs ached, only to be dragged naked to the curb by noon."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    content = ''.join([TEXT, chr(10)])
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("invalid content")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(path)
    print(len(content))

if __name__ == "__main__":
    main()
