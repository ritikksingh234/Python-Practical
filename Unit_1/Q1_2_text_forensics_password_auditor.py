# Name: Ritik Kumar Singh
# Roll Number: RU-25-11184
# Unit: 1
# Question Number: 1.2

import re

paragraph = input("Enter a multi-word paragraph: ").strip()
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
print("Palindrome words:", palindrome_words if palindrome_words else "None")
print("Reversed words:", [w[::-1] for w in words])

# Mask an email address or phone-like number in the paragraph.
masked = re.sub(r"([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})",
                r"\1***\2", paragraph)
masked = re.sub(r"\b(\d{2})\d{4,}(\d{2})\b", r"\1****\2", masked)
print("Masked preview:", masked)

checks = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]
labels = ["Length at least 10", "Mixed uppercase and lowercase",
          "Contains a digit", "Contains a symbol", "No spaces"]
print("\n--- PASSWORD POLICY ---")
for label, passed in zip(labels, checks):
    print(f"{label}: {'PASS' if passed else 'FAIL'}")
score = sum(checks)
print("Password strength:", score, "/ 5")
