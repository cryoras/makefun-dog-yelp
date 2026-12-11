import os


# The blue mat makes the review belong to one household's morning ritual.
# Calling the owner a table lets the dog mistake yoga for food service.
# Salty legs give the dog a concrete reason to return despite the complaint.
REVIEW = "3/5. Every morning she becomes a table on the blue mat. Nothing served. I come back for the salty legs."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as output:
        output.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
