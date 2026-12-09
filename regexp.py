import re
pattern = r"[a-z]\d+"
text = "a123"
match = re.match(pattern, text)
print(bool(match))
text2 = "x1 y22 wer 234 z333"
matches = re.findall(pattern, text2)
print(matches)