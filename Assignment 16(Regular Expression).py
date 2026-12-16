import re



text = "Python is a programming language. Python is easy to learn."

# 1. search() - Search for a pattern
result = re.search("Python", text)
print("search():", result.group() if result else "Pattern not found")

# 2. match() - Check pattern at the beginning
result = re.match("Python", text)
print("match():", result.group() if result else "Pattern not found")

# 3. findall() - Find all occurrences
result = re.findall("Python", text)
print("findall():", result)

# 4. finditer() - Find all matches
print("finditer():")
for match in re.finditer("Python", text):
    print("Found:", match.group(), "at position", match.start())

# 5. sub() - Replace the matching pattern
result = re.sub("Python", "Java", text)
print("sub():", result)

# 6. split() - Split the string using a pattern
result = re.split(" ", text)
print("split():", result)

# 7. Email Validation
email = "student@gmail.com"
pattern = r"^[\w.-]+@[\w.-]+\.\w+$"
if re.match(pattern, email):
    print("Email is valid")
else:
    print("Email is invalid")

"""
OUTPUT
search(): Python
match(): Python
findall(): ['Python', 'Python']
finditer():
Found: Python at position 0
Found: Python at position 34
sub(): Java is a programming language. Java is easy to learn.
split(): ['Python', 'is', 'a', 'programming', 'language.', 'Python', 'is', 'easy', 'to', 'learn.']
Email is valid"""
