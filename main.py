import os

_FRAGMENTS = (
    "I kept all 400 config lines ",
    "because line 237 says DO NOT DELETE, ",
    "and Hello World has obeyed it ever since.",
)


def _build_line():
    return "".join(_FRAGMENTS)


LINE = _build_line()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
