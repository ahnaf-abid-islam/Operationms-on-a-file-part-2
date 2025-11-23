import os

# Writing into Codingal.txt
with open('Codingal.txt', 'w') as file:
    file.write("Hi! I am Penguin and I am 1 yr old.")

# Reading from Codingal.txt
with open('Codingal.txt', 'r') as file:
    data = file.readlines()
    print("Words in this file are.....")
    for line in data:
        word = line.split()
        print(word)

# Creating New_file.txt (only if it doesn't already exist)
try:
    new_file = open('New_file.txt', 'x')
    new_file.close()
except FileExistsError:
    print("New_file.txt already exists")

print("Checking if New_file exists or not.....")
if os.path.exists("New_file.txt"):
    os.remove("New_file.txt")
else:
    print("The file does not exist")

# Creating New_file.txt again (this time with write mode)
with open("New_file.txt", "w") as my_file:
    my_file.write("Hi! I am Penguin and I am 1 yr old")

# Handling folder deletion safely
if os.path.exists('Folder'):
    os.rmdir('Folder')
else:
    print("Folder not found")

# --- MERGING STARTS (Codingal.txt must still exist here) ---
with open('Codingal.txt') as fp:
    data1 = fp.read()

with open('sample_doc.txt') as fp:
    data2 = fp.read()

data1 += "\n" + data2

print("Merging two files......")
with open('MergedFile.txt', 'w') as fp:
    fp.write(data1)
    
if os.path.exists('Codingal.txt'):
    os.remove('Codingal.txt')
