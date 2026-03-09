import os
import datetime

def search(path):
    targets = []

    for root, dirs, files in os.walk(path):
        for filename in files:
            if "infect_me" in filename and filename.endswith(".py"):
                targets.append(os.path.join(root, filename))

    return targets


def simulate_infection(files):
    print("\nSimulation started:", datetime.datetime.now())
    print("-----------------------------------")

    for file in files:
        print("[SIMULATION] Would infect:", file)

    print("-----------------------------------")
    print("Total targets:", len(files))


def main():
    base_path = os.path.dirname(os.path.abspath(__file__))
    targets = search(base_path)
    simulate_infection(targets)


if __name__ == "__main__":
    main()