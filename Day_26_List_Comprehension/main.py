with open("file1.txt", "r") as file1:
    file1_content = file1.read().splitlines()

with open("file2.txt", "r") as file2:
    file2_content = file2.read().splitlines()


# with open("file1.txt", "r") as file1:
#     file1_content = [line.strip() for line in file1 if line.strip()]
#
# with open("file2.txt", "r") as file2:
#     file2_content = [line.strip() for line in file2 if line.strip()]

new_file = [num for num in file1_content if num in file2_content]

new_file_unique = [num for num in file2_content if num not in file1_content]

total_nr = [num for num in file1_content if num in file2_content] + file2_content

sum_total = sum(int(num) for num in file1_content + file2_content if num)

print(new_file)
print(new_file_unique)
print(total_nr)
print(sum_total)

