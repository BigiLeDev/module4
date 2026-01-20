if __name__ == "__main__":
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===")

    print("\nInitializing new storage unit: new_discovery.txt")
    file = open("new_discovery.txt", "w+")
    print("Storage unit created successfully...\n")

    print("Inscribing preservation data...")
    file.write("[ENTRY 001] New quantum algorithm discovered\n")
    print(r"{[}ENTRY 001{]} New quantum algorithm discovered")
    file.write("[ENTRY 002] Efficiency increased by 347%\n")
    print(r"{[}ENTRY 002{]} Efficiency increased by 347%")
    file.write("[ENTRY 003] Archived by Data Archivist trainee")
    print(r"{[}ENTRY 003{]} Archived by Data Archivist trainee")
    file.close()
    print("\nData inscription complete. Storage unit sealed.")
    print("Archive 'new_discovery.txt' ready for long-term preservation.")
