# Day 24 – File Handling & Mail Merge

## 1. Opening and Reading Files

Use `open()` to open a file.

```python
with open("file.txt") as file:
    content = file.read()
```

- `open()` – opens a file.
- `with` – automatically closes the file when the block finishes.
- `.read()` – reads the entire file as a string.

### Reading Lines

```python
with open("names.txt") as file:
    names = file.read().splitlines()
```

`.splitlines()` converts the text into a list of lines and removes newline characters.

Example:

```python
# File content:
Alex Morgan
Emma Wilson
Oliver Smith

# Result:
names = ["Alex Morgan", "Emma Wilson", "Oliver Smith"]
```

### Alternative: readlines()

```python
with open("names.txt") as file:
    names = file.readlines()
```

`.readlines()` returns a list of lines, but the strings usually retain their newline characters (`\n`).

Use `.strip()` to remove surrounding whitespace:

```python
for name in names:
    name = name.strip()
```

---

## 2. File Modes

The `mode` argument determines how a file is opened.

| Mode | Description |
|---|---|
| `"r"` | Read – reads an existing file |
| `"w"` | Write – creates or overwrites a file |
| `"a"` | Append – adds content to the end of a file |
| `"x"` | Exclusive creation – creates a new file, fails if it already exists |

Examples:

**Read a file:**

```python
with open("data.txt", mode="r") as file:
    content = file.read()
```

**Write to a file:**

```python
with open("output.txt", mode="w") as file:
    file.write("Hello Python!")
```

**Append to a file:**

```python
with open("log.txt", mode="a") as file:
    file.write("New entry\n")
```

Important:
- `"w"` deletes the existing content before writing.
- `"a"` preserves existing content and adds new content.
- `"r"` is the default mode.

---

## 3. Writing Files

Use `.write()` to write a string into a file.

```python
with open("output.txt", mode="w") as file:
    file.write("Hello World!")
```

To write multiple lines:

```python
with open("output.txt", mode="w") as file:
    file.write("First line\n")
    file.write("Second line\n")
```

Remember: `.write()` does not automatically add a newline.

---

## 4. String Methods

### replace()

Replaces one part of a string with another.

```python
message = "Hello [name]"

new_message = message.replace("[name]", "Alex")

print(new_message)
# Hello Alex
```

Important: `.replace()` returns a new string. It does not modify the original string.

### strip()

Removes whitespace from the beginning and end of a string.

```python
name = "  Alex Morgan  "

clean_name = name.strip()

print(clean_name)
# Alex Morgan
```

### splitlines()

Splits a string into a list of lines.

```python
text = "Alex\nEmma\nOliver"

names = text.splitlines()

print(names)
# ['Alex', 'Emma', 'Oliver']
```

---

## 5. F-Strings

F-strings allow variables to be inserted directly into strings.

```python
name = "Alex"

filename = f"letter_for_{name}.txt"

print(filename)
# letter_for_Alex.txt
```

Useful when creating dynamic filenames or messages.

---

## 6. Mail Merge Project – Day 24

### Project Structure

```text
day_24/
│
├── Input/
│   ├── names/
│   │   └── guest_names.txt
│   │
│   └── letters/
│       └── starting_letter.txt
│
└── Output/
    └── readyToSend/
```

### Input: guest_names.txt

```text
Alex Morgan
Emma Wilson
Oliver Smith
Sophia Brown
```

### Input: starting_letter.txt

```text
Dear [name],

You are invited to our special event!

We hope to see you there.

Best regards,
The Event Team
```

### Python Solution

```python
# Placeholder to be replaced with each guest's name
PLACEHOLDER = "[name]"

# Read all guest names into a list
with open("./Input/names/guest_names.txt") as file:
    names = file.read().splitlines()

# Read the original letter template
with open("./Input/letters/starting_letter.txt") as letter_file:
    letter_content = letter_file.read()

# Generate a personalized letter for each guest
for name in names:

    # Replace the placeholder with the current guest's name
    new_letter = letter_content.replace(PLACEHOLDER, name)

    # Create a new file for each guest
    with open(
        f"./Output/readyToSend/letter_for_{name}.txt",
        mode="w"
    ) as completed_letter:

        # Write the personalized letter
        completed_letter.write(new_letter)
```

### How the Project Works

1. Read the guest names from a text file.
2. Read the letter template.
3. Loop through every guest name.
4. Replace `[name]` with the current guest's name.
5. Create a new text file.
6. Write the personalized letter into that file.

---

## 7. Common Errors

| Error | Cause | Solution |
|---|---|---|
| `FileNotFoundError` | File or directory does not exist | Check the file path |
| `PermissionError` | No permission to access a file | Check file permissions |
| `NameError` | Variable is not defined | Check variable names |
| `FileExistsError` | File already exists when using `"x"` | Choose another filename or check first |

### Important: File Paths

Relative paths depend on the current working directory.

```python
"./Input/names/guest_names.txt"
```

This means Python looks for the `Input` directory inside the current working directory.

Check the current working directory:

```python
import os

print(os.getcwd())
```

---

## 8. Quick Reference

| Task | Python |
|---|---|
| Open a file | `open("file.txt")` |
| Read everything | `file.read()` |
| Read all lines | `file.readlines()` |
| Split text into lines | `text.splitlines()` |
| Remove whitespace | `text.strip()` |
| Replace text | `text.replace(old, new)` |
| Write to a file | `file.write(text)` |
| Insert variables into strings | `f"Hello {name}"` |
| Append to a file | `open("file.txt", "a")` |
| Check current directory | `os.getcwd()` |

---

## 9. Practice Challenges

- [ ] Read a text file containing 10 names.
- [ ] Convert the names into a list using `.splitlines()`.
- [ ] Read a letter template.
- [ ] Replace a placeholder with each name.
- [ ] Generate one personalized file per person.
- [ ] Create a log file using append mode (`"a"`).
- [ ] Handle missing directories using `os` or `pathlib`.

**Main takeaway:** File handling allows Python programs to read, create, modify, and organize information stored outside the program.