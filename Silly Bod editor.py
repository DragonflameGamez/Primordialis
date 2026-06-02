import re
import os

def parse_bod_file(file_path):
    with open(file_path, "rb") as f:
        data = bytearray(f.read())
    
    # Regex for 4 characters (letters or numbers)
    pattern = rb'[A-Za-z0-9]{4}'
    matches = [(m.start(), m.group().decode('ascii')) for m in re.finditer(pattern, data)]
    return matches, data

target_file = input("Enter the path to the .bod file: ").strip().replace('"', '')

if os.path.exists(target_file):
    found_tags, full_data = parse_bod_file(target_file)
    
    while True:
        print("\n--- Found Tags ---")
        for i, (offset, tag) in enumerate(found_tags):
            print(f"{i}: {tag} (at {hex(offset)})")
        
        choice = input("\nIndex to modify (or 'q' to save and quit): ")
        if choice.lower() == 'q':
            with open(target_file, "wb") as f:
                f.write(full_data)
            print("Changes saved. Exiting.")
            break
            
        try:
            idx = int(choice)
            if 0 <= idx < len(found_tags):
                offset, tag = found_tags[idx]
                
                # Take 4-character input and convert to bytes
                new_val = input(f"Enter 4-character ID for {tag}: ")[:4].ljust(4)
                full_data[offset:offset+4] = new_val.encode('ascii')
                print(f"Patched {tag} at {hex(offset)} with '{new_val}'")
            else:
                print("Index out of range.")
        except ValueError:
            print("Invalid input.")
else:
    print("File not found.")
