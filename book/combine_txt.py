import os

# Use the correct absolute path to your folder
folder_path = r"combined_book"
output_file = "all5books.txt"

# Collect all .txt files
files = [f for f in os.listdir(folder_path) if f.endswith(".txt")]

# Sort by book number and sub-number (book1_1, book1_2, book2_1, ...)
files.sort(key=lambda x: (
    int(x.split("_")[0].replace("book", "")),  # book number
    int(x.split("_")[1].replace(".txt", ""))   # sub number
))

with open(output_file, "w", encoding="utf-8") as outfile:
    for filename in files:
        file_path = os.path.join(folder_path, filename)
        with open(file_path, "r", encoding="utf-8", errors="ignore") as infile:
            outfile.write(infile.read())
            outfile.write("\n\n")  # clearer separation
