# Placeholder that will be replaced with each guest's name
PLACEHOLDER = "[name]"

# Open the file containing the guest names
# read() reads the entire file
# splitlines() converts the text into a list and removes newline characters
with open("./Input/names/guest_names.txt") as file:
    names = file.read().splitlines()


# Open the template letter and read its entire content
with open("./Input/letters/starting_letter.txt") as letter_file:
    letter_content = letter_file.read()


# Loop through each name in the list
for name in names:

    # Replace the placeholder [name] with the current guest's name
    new_letter = letter_content.replace(PLACEHOLDER, name)

    # Create a new file for each guest
    # The f-string dynamically inserts the guest's name into the filename
    # Mode "w" opens the file for writing (creates it if it doesn't exist)
    with open(f"./Output/readyToSend/letter_for_{name}.txt", mode="w") as completed_letter:

        # Write the personalized letter into the new file
        completed_letter.write(new_letter)



# PLACEHOLDER = "[name]"
#
# with open("./Input/names/guest_names.txt") as file:
#     names = file.read().splitlines()
#
# with open("./Input/letters/starting_letter.txt", mode="r") as letter_file:
#     letter_content = letter_file.read()
#     for name in names:
#         stripped_name =name.strip()
#         new_letter = letter_content.replace(PLACEHOLDER, stripped_name)
#         with open(f"./Output/readyToSend/letter_for_{stripped_name}.txt", mode="w") as completed_letter:
#             completed_letter.write(new_letter)