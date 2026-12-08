import os

ENTRY = (
    "BTC bounces to $49,500 tomorrow as the FOMC meeting opens and rate-cut "
    "hopes pull dip buyers back in after the flush to $47,500, reclaiming "
    "the breakdown level. "
    "Call is dead if BTC closes below $46,000."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
