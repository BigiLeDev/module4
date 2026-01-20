if __name__ == "__main__":
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===")

    print("\nAccessing Storage Vault: ancient\\_fragment.txt")
    try:
        file = open("ancient_fragment.txt", "r")
        print("Connection established...\n")

        content = file.read()
        print("RECOVERED DATA:")
        print(content)

        file.close()
        print("\nData recovery complete. Storage unit disconnected.")
    except FileNotFoundError:
        print("ERROR: Storage vault not found.")
