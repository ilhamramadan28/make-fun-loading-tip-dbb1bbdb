import os

TIP = (
    "Tip: The laundry chair isn't furniture, it's a save point — "
    "anything left there respawns tomorrow as 'clean enough.'"
)

assert len(TIP) <= 160, len(TIP)
assert len(TIP.split()) <= 25, len(TIP.split())


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TIP)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
