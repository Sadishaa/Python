# %%
#=========================================
#File handling 
#=========================================
print("""
FILE HANDLING IN PYTHON

File handling is used to:
1. Create files
2. Read files r
3. Write files w
4. Append data a
5. Delete files
6. Create mode
""")

# f = open('Doubts.txt', 'r')
# print(f)
# text=f.read()
# print(text)
# f.close()

# f2 = open('FileTest.txt', 'w') #
# text1=f2.write("I am trying out stuff")
# #text_1=f2.read() # not readable since the file is open
# print(text1) # returns number of chars
# f2.close()

# f3 = open('FileTest.txt', 'rb') #binary form (rt->txt)
# print(f3)
# text3=f3.read()
# print(text3)
# f3.close()


# f4 = open('FileTest.txt', 'a') #binary form (rt->txt)
# text4=f4.write("I am trying out stuff")
# print(f4)
# f4.close()

# OR
#IMPORTANT =====================
# with open('FileTest.txt','a') as f5:
#     f5.write("I am inside")


# %%
with open('Doubts.txt', 'r') as f:
    while True:
        line = f.readline()   # read one line
        if not line:
            break
        parts = line.split()
        m1 = parts[0]
        m2 = parts[1]
        m3 = parts[2]
        print(m1, m2, m3)
# %%

f=open('Test.txt', "w") 
lines=["line1\n", "Yeh iterable lines pe likhta hai\n"]
f.writelines(lines)
f.close()

# %%
#=====================
# seek() and tell()

with open("FileTest.txt", "r") as f2:
    f2.seek(10) #moves to current position within a file. The position in bytes and you can either move forward or backwared from current position
    
    data=f2.read(5)
    print(data)
    
    
# %%

with open("FileTest.txt", "r") as f2:
    f2.seek(10) #moves to current position within a file. The position in bytes and you can either move forward or backwared from current position
    
    data=f2.read(5) # reades next 5 bytes from 10th position
    print(data)
    

# %%
with open("Doubts.txt", "r") as f:
    print(f.tell())   # current position of the file pointer (cursor) -> here file open so, 0
    data = f.read(5) # read 5 bytes from 0
    print(data)
    print(f.tell())   # new position after 5 bytes is 5

# %%
with open("Test.txt", "w") as f:
    f.write("Hello World\nHi my name is Sadisha")
    f.truncate(5) #cuts/removes content from a file. It keeps only the specified number of bytes/characters.

# %%
#CSV FILES

import csv

# =========================================
# 1. WRITING CSV FILE
# =========================================

data = [
    ["name", "age", "city"],
    ["Anaisha", 22, "Balasore"],
    ["Rahul", 24, "Bhubaneswar"],
    ["Priya", 21, "Cuttack"]
]

with open("students.csv", "w", newline="") as file:

    writer = csv.writer(file)

    # write multiple rows
    writer.writerows(data)

print("CSV File Created Successfully")


# =========================================
# 2. APPENDING NEW ROW
# =========================================

with open("students.csv", "a", newline="") as file:

    writer = csv.writer(file)

    # write single row
    writer.writerow(["Amit", 25, "Delhi"])

print("New Row Added")


# =========================================
# 3. READING CSV FILE
# =========================================

print("\nREADING CSV FILE")

with open("students.csv", "r") as file:

    reader = csv.reader(file)

    for row in reader:
        print(row)


# =========================================
# 4. SKIPPING HEADER
# =========================================

print("\nSKIPPING HEADER")

with open("students.csv", "r") as file:

    reader = csv.reader(file)

    next(reader)   # skip first row

    for row in reader:
        print(row)


# =========================================
# 5. ACCESSING COLUMNS
# =========================================

print("\nACCESSING COLUMNS")

with open("students.csv", "r") as file:

    reader = csv.reader(file)

    next(reader)

    for row in reader:

        name = row[0]
        age = row[1]
        city = row[2]

        print("Name:", name)
        print("Age:", age)
        print("City:", city)
        print()


# =========================================
# 6. USING DictReader
# =========================================

print("\nUSING DICTREADER")

with open("students.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        print(
            row["name"],
            row["age"],
            row["city"]
        )


# =========================================
# 7. USING DictWriter
# =========================================

with open("employees.csv", "w", newline="") as file:

    fields = ["name", "salary"]

    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()

    writer.writerow({
        "name": "Anaisha",
        "salary": 50000
    })

    writer.writerow({
        "name": "Rahul",
        "salary": 60000
    })

print("\nEmployees CSV Created")


# =========================================
# 8. READ EMPLOYEE CSV
# =========================================

print("\nREADING EMPLOYEE CSV")

with open("employees.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:
        print(row)


# =========================================
# 9. TELL FUNCTION
# =========================================

print("\nTELL FUNCTION")

with open("students.csv", "r") as file:

    print("Initial Position:", file.tell())

    file.read(10)

    print("After Reading 10 Chars:", file.tell())


# =========================================
# 10. TRUNCATE FUNCTION
# =========================================

print("\nTRUNCATE FUNCTION")

with open("temp.txt", "w+") as file:

    file.write("Python Networking Automation")

    file.seek(0)

    file.read(6)

    position = file.tell()

    print("Current Position:", position)

    file.truncate(position)

print("Temp File Truncated")


# =========================================
# 11. READ TRUNCATED FILE
# =========================================

with open("temp.txt", "r") as file:

    print("\nTEMP FILE CONTENT")

    print(file.read())

# %%
