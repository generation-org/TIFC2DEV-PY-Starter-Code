import csv
import sys
from pathlib import Path


def count_posts(folder):
    post_counts = {}

    for path in Path(folder).glob("*.csv"):
        with open(path, newline="") as f:
            reader = csv.reader(f)

            next(reader)
            next(reader)
            next(reader)

            for line_number, row in enumerate(reader, start=4):
                if len(row) < 4 or not row[0].strip():
                    print(f"Skipping bad row {line_number} in {path.name}")
                    continue

                username = row[0].strip()
                post_counts[username] = post_counts.get(username, 0) + 1

    return post_counts


def write_summary(post_counts, output_path):
    with open(output_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["username", "post_count"])

        for username, count in sorted(
            post_counts.items(),
            key=lambda item: item[1],
            reverse=True
        ):
            writer.writerow([username, count])


INPUT_FOLDER = "client_data"
OUTPUT_FILE = "summary.csv"

if __name__ == "__main__":
    folder = Path(INPUT_FOLDER)

    if not folder.exists():
        print(f"Input folder not found: {folder}")
        sys.exit(1)

    files = list(folder.glob("*.csv"))

    if not files:
        print(f"No CSV files found in {folder}")
        sys.exit(1)

    post_counts = count_posts(folder)
    write_summary(post_counts, OUTPUT_FILE)

    if not post_counts:
        print(
            f"Warning: no posts were counted, so {OUTPUT_FILE} "
            "contains only its header row"
        )