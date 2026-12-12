"""Write the one-line expired-session notice to /output/entry.txt.

The competition gate checks that the file is UTF-8 text of
1 to 199 characters and not only white space.
"""

import os

LINE = (
    "Your session expired at 99% complete. Log in again "
    "— the form remembers nothing, but we're confident you do."
)


def main() -> None:
    # Local grade runs may point MAKEFUN_OUTPUT_DIR elsewhere;
    # the graded run writes to /output/entry.txt.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
