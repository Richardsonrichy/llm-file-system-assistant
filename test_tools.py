from fs_tools import (
    read_file,
    list_files,
    search_in_file,
    write_file,
    search_in_all_files
)

print("---- LIST FILES ----")
files = list_files("resumes")
for f in files:
    print(f)

print("\n---- READ FILE ----")
read_result = read_file("resumes/resume_john.txt")
print(read_result)

print("\n---- SEARCH IN FILE ----")
search_result = search_in_file("resumes/resume_john.txt", "python")
print(search_result)

print("\n---- SEARCH IN ALL FILES ----")
search_all = search_in_all_files("resumes", "python")
print(search_all)

print("\n---- WRITE FILE ----")
write_result = write_file("output/summary.txt", "This is a summary file created for testing.")
print(write_result)