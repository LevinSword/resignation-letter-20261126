"""make.fun The Funniest One-Line Resignation Letter entry.

Writes a one-line cron / retry / rate-limit themed resignation
letter (1-140 chars) to /output/entry.txt in the offline sandbox,
and prints it to stdout.
"""

import os

ENTRY = "I quit - my cron job retried 3 times, hit the rate limit, and so did I."


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
