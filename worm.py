import os
import datetime

ALERT = "# ALERT: File has been marked as infected for testing\n"

def search(path):
    targets = []

    for root, dirs, files in os.walk(path):
        for filename in files:
            if "infect_me" in filename and filename.endswith(".py"):
                targets.append(os.path.join(root, filename))

    return targets


def mark_files(files):
    print("\nProcess started:", datetime.datetime.now())
    print("-----------------------------------")

    for file in files:
        with open(file, "a") as f:
            f.write("\n" + ALERT)

        print("Marked:", file)

    print("-----------------------------------")
    print("Total files modified:", len(files))


def main():
    base_path = os.path.dirname(os.path.abspath(__file__))
    targets = search(base_path)
    mark_files(targets)


if __name__ == "__main__":
    main()