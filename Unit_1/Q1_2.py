# Name: Shiwank Trivedi | Roll No: 11385 | Unit: 1 | Question: 1.2
import re
from collections import Counter

paragraph = input("Enter a paragraph: ").strip()
password = input("Enter a candidate password: ")

words = re.findall(r"\b\w+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
counts = {
    "uppercase": sum(ch.isupper() for ch in paragraph),
    "lowercase": sum(ch.islower() for ch in paragraph),
    "digits": sum(ch.isdigit() for ch in paragraph),
    "special symbols": sum(not ch.isalnum() and not ch.isspace() for ch in paragraph),
    "spaces": sum(ch.isspace() for ch in paragraph)
}
palindromes = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
reversed_words = [w[::-1] for w in words]

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
for label, value in counts.items():
    print(f"{label.title()}: {value}")
print("Palindrome words:", palindromes if palindromes else "None")
print("Reversed words:", reversed_words)

# Mask email addresses and phone-like digit sequences in a preview.
masked = re.sub(r"([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})",
                r"\1***\2", paragraph)
masked = re.sub(r"\b(\d{2})\d+(\d{2})\b", r"\1******\2", masked)
print("Masked preview:", masked)

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]
score = sum(rules)
print("\n--- PASSWORD AUDIT ---")
labels = ["At least 10 characters", "Mixed uppercase and lowercase",
          "Contains a digit", "Contains a symbol", "No spaces"]
for label, passed in zip(labels, rules):
    print(f"{label}: {'PASS' if passed else 'FAIL'}")
print(f"Password strength: {score}/5")
