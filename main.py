"""Load-Bearing Excuse: write the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "It was temporary until three downstream services started parsing its bug "
    "as a spec; removing it now is a breaking change nobody budgeted a migration for."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
