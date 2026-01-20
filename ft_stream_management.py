import sys

if __name__ == "__main__":
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    sys.stdout.write("Input Stream active. Enter archivist ID: ")
    sys.stdout.flush()
    archivist_id = sys.stdin.readline().rstrip()

    sys.stdout.write("Input Stream active. Enter status report: ")
    sys.stdout.flush()
    archivist_message = sys.stdin.readline().rstrip()

    sys.stdout.write("\n{[}STANDARD{]} Archive status from ")
    sys.stdout.write(f"{archivist_id}: {archivist_message}\n")

    sys.stderr.write("{[}ALERT{]} System diagnostic: "
                     "Communication channels verified\n")
    sys.stdout.write("{[}STANDARD{]} Data transmission complete\n")

    print("\nThree-channel communication test successful.")
