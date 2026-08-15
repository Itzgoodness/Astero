import os
import platform
import json
import time

INDEX_FILE = "file_index.json"

def _on_walk_error(error):
    """
    Callback for os.walk to silently ignore permission errors 
    that are common when scanning folders.
    """
    if isinstance(error, PermissionError):
        pass
    else:
        pass

def build_index(search_path: str = None, force: bool = False):
    """
    Scans the directory and builds a JSON index of all files.
    """
    search_dir = search_path if search_path else os.path.expanduser("~")
    
    if not force and os.path.exists(INDEX_FILE):
        return  # Already built
        
    print(f"Building file index for '{search_dir}'... This may take a few minutes the first time.")
    index = {}
    
    for root, dirs, files in os.walk(search_dir, onerror=_on_walk_error):
        for file in files:
            full_path = os.path.join(root, file)
            file_lower = file.lower()
            if file_lower not in index:
                index[file_lower] = []
            index[file_lower].append(os.path.abspath(full_path))
            
    with open(INDEX_FILE, 'w', encoding='utf-8') as f:
        json.dump(index, f)
    print("Index build complete!")

def load_index() -> dict:
    """Loads the JSON index into memory."""
    if not os.path.exists(INDEX_FILE):
        build_index()
    with open(INDEX_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def refresh_index(search_path: str = None):
    """Manually forces a rebuild of the index."""
    build_index(search_path, force=True)

def search_file_exact(filename: str, search_path: str = None) -> list[str]:
    """
    Search for an exact filename using the JSON index.
    """
    if not os.path.exists(INDEX_FILE):
        build_index(search_path)
        
    index = load_index()
    file_lower = filename.lower()
    
    # O(1) instant lookup
    return index.get(file_lower, [])

def search_file_partial(partial_name: str, search_path: str = None) -> list[str]:
    """
    Search for files that contain a specific string using the JSON index.
    """
    if not os.path.exists(INDEX_FILE):
        build_index(search_path)
        
    index = load_index()
    search_lower = partial_name.lower()
    
    found_paths = []
    # O(N) lookup over filenames instead of traversing the hard drive
    for file_key, paths in index.items():
        if search_lower in file_key:
            found_paths.extend(paths)
            
    return found_paths

# Example usage:
if __name__ == "__main__":
    file = "main.py"
    print(f"Current OS: {platform.system()}")
    user_home = os.path.expanduser("~")
    
    print(f"\nTesting fast file search for '{file}'...")
    
    # Time the search to show how fast it is
    start_time = time.time()
    results = search_file_partial(file)
    end_time = time.time()
    
    if results:
        print(f"\nFound {len(results)} instances of '{file}' (took {end_time - start_time:.4f} seconds):")
        # Only print first 5 to avoid console spam
        for res in results[:5]:
            print(f" - {res}")
        if len(results) > 5:
            print(f" ... and {len(results) - 5} more.")
    else:
        print(f"\nCould not find '{file}'")
