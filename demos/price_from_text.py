# given, Class 2: read the price with our own rules
import re
import sys

message = " ".join(sys.argv[1:])
rule_1 = re.search(r"\d+", message)
rule_2 = re.search(r"(?:under|than|up to|max)\D*(\d+)", message)
print("rule 1, the first number:                       ", rule_1.group() if rule_1 else "not found")
print("rule 2, the number after under, than, up to, max:", rule_2.group(1) if rule_2 else "not found")
