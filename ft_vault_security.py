if __name__ == "__main__":
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")

    print("Initiating secure vault access...")
    try:
        with open("classified_data.txt", "r") as file:
            print("Vault connection established with failsafe protocols\n")
            print("SECURE EXTRACTION:")
            print(file.read())

        with open("classified_data.txt", "a") as file:
            print("\nSECURE PRESERVATION:")
            file.write("\n[CLASSIFIED] New security protocols archived")
            print("{[}CLASSIFIED{]} New security protocols archived")
            print("Vault automatically sealed upon completion\n")
    except Exception as e:
        print(f"Error: {e}")
    print("All vault operations completed with maximum security")
