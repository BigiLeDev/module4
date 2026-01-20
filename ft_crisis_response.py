def open_file(filename: str):
    print(f"CRISIS ALERT: Attempting access to '{filename}'...")
    try:
        with open(filename, "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable\n")
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained")
    except Exception:
        print("là mon reuf je peux plus rien pour toi")


if __name__ == "__main__":
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")

    open_file("lost_archive.txt")
    open_file("classified_vault.txt")

    print("\nROUTINE ACCESS: Attempting access to 'standard_archive.txt'...")
    try:
        with open("standard_archive.txt", "r") as file:
            print(f"SUCCESS: Archive recovered - ``{file.read()}''")
        print("STATUS: Normal operations resumed")
    except Exception:
        print("Maybe launch data_generator.py before launching this code ?")

    print("\nAll crisis scenarios handled successfully. Archive secure.")
