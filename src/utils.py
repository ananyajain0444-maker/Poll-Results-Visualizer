import os

def create_folders():
    folders = ['data/raw', 'data/processed', 'outputs', 'images']
    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    print("📂 Required folders ensured")