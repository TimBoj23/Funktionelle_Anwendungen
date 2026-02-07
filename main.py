from Sortier_Algorithmen.filesorting import sorting_files

with open('path.txt', 'r') as f:
    path = f.read().strip()

sorting_files(path)