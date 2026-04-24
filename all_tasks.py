# Task 1
students = {
    "Aisha": {"Level": 5, "grade": "A"},
    "Rahi": {"Level": 4, "grade": "B"}
}
students["Lina"] = {"Level": 3, "grade": "A+"}
students["Rahi"]["Level"] += 1
for name, info in students.items():
    print(name, ":", info["grade"])
print("Aisha's grade:", students["Aisha"]["grade"])

# Task 2
students_list = ['John', 'Sara', 'John', 'Mike', 'Sara']
print("Unique attendees:", set(students_list))

# Task 3
thesaurus = {
    "Happy": ["Joyful", "Glad", "Cheerful"],
    "Sad": ["Upset", "Gloomy", "Mournful"],
    "Big": ["Large", "Huge", "Giant"]
}
word = input("Enter a word: ")
synonyms = thesaurus.get(word)
if synonyms:
    print("First synonym:", synonyms[0])
else:
    print("Word not found.")

# Task 4
books = {
    "The Kite Runner": 3,
    "A Song of Ice and Fire": 2,
    "Ami Misir Ali": 5
}
books["To Kill a Mockingbird"] = 4
books["The Kite Runner"] += 1
print("The Alchemist exists" if "The Alchemist" in books else "The Alchemist does NOT exist")
for title, count in books.items():
    print(title, ":", count)

# Task 5
sentence = input("Enter a sentence: ")
words = sentence.lower().split()
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
for word, count in word_count.items():
    print(word, ":", count)
