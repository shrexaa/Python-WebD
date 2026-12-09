import re
pattern = r"^Hello"
text = "Hello, world!"
match = re.match(pattern, text)
print(f"found:{bool(match)}")