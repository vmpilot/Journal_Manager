from main import FILE_NAME

# Write method

def write_entry(FILE_NAME, entry):
    with open(FILE_NAME, 'a') as file:
        file.write("* " + entry + '\n')
    print(f"Entry written to {FILE_NAME}")
    
# Read method

def read_entries(FILE_NAME):
    with open(FILE_NAME, 'r') as file:
        entries = file.readlines()
    return [entry.strip() for entry in entries]
    
# Search method

def search_entries(FILE_NAME, keyword):
    entries = read_entries(FILE_NAME)
    results = [entry for entry in entries if keyword in entry]
    return results
        
    