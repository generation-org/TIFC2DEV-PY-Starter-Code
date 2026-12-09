import csv
from pathlib import Path

# provided: sorts biggest count first
def count_posts(folder):
    post_counts = {}

    for path in Path(folder).glob("*.csv"):
        with open(path, newline="") as f:
            reader = csv.reader(f)

            next(reader)
            next(reader)
            next(reader)

            for row in reader:
                username = row[0]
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


if __name__ == "__main__":
    post_counts = count_posts("client_data")
    write_summary(post_counts, "summary.csv")