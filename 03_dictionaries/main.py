"""Dictionary basics, counting and merging."""

from collections import Counter

person = {"name": "Bob", "age": 25}
person["city"] = "Paris"
print("Person:", person)
print("Age or default:", person.get("age", 0), person.get("email", "n/a"))

for key, value in person.items():
    print(f"  {key} -> {value}")

# Dictionary comprehension
squares = {n: n ** 2 for n in range(1, 6)}
print("Squares:", squares)

# Counting words
text = "the quick brown fox jumps over the lazy dog the end"
counts = Counter(text.split())
print("Most common:", counts.most_common(2))

# Merge dictionaries (Python 3.9+)
merged = {"a": 1} | {"b": 2}
print("Merged:", merged)
