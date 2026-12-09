# =============================================================================
# TIFC2DEV-PY-WR-03-csv_demo.py
# Instructor demo: reading and writing CSV files with the csv module.
# posts.csv must be in the same folder as this script.
#
# Set RUN_DEMO to the demo you want, save, then run the file.
# =============================================================================
import csv

RUN_DEMO = 1


# DEMO 1: Read each row as a dictionary
if RUN_DEMO == 1:
    with open("posts.csv", "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(row["author"], row["likes"])


# DEMO 2: Every value comes back as a string
# Ask learners to predict the type before running. The comparison crashes.
if RUN_DEMO == 2:
    with open("posts.csv", "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(type(row["likes"]))
            print(row["likes"] > 20)


# DEMO 3: Filter rows and write them to a new CSV file
if RUN_DEMO == 3:
    popular = []
    with open("posts.csv", "r", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            if int(row["likes"]) >= 20:
                popular.append(row)

    with open("top_posts.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["author", "text", "likes"])
        writer.writeheader()
        writer.writerows(popular)

    print(f"Wrote {len(popular)} posts to top_posts.csv")
