"""
Name: Anjali Nandanwar
Roll Number: RU-25-10205    
Unit: 1
Question Number: 1.2
"""

import re


def mask_contact(text: str) -> str:
    email_match = re.search(r"([\w.+-]+)@([\w.-]+)", text)
    if email_match:
        user, domain = email_match.groups()
        masked_user = user[0] + "*" * max(1, len(user) - 1)
        text = text.replace(email_match.group(0), f"{masked_user}@{domain}", 1)

    phone_match = re.search(r"\b(\+?\d[\d -]{7,}\d)\b", text)
    if phone_match:
        digits = re.sub(r"\D", "", phone_match.group(0))
        masked_phone = "*" * max(0, len(digits) - 2) + digits[-2:]
        text = text.replace(phone_match.group(0), masked_phone, 1)

    return text


def audit_password(password: str) -> tuple[int, list[str]]:
    checks = [
        (len(password) >= 10, "Length >= 10"),
        (any(c.islower() for c in password) and any(c.isupper() for c in password), "Mixed case"),
        (any(c.isdigit() for c in password), "Contains digit"),
        (any(not c.isalnum() and not c.isspace() for c in password), "Contains symbol"),
        (not any(c.isspace() for c in password), "No spaces"),
    ]
    score = sum(1 for ok, _ in checks if ok)
    failed = [label for ok, label in checks if not ok]
    return score, failed


def main() -> None:
    paragraph = input("Enter a paragraph: ").strip()
    password = input("Enter a candidate password: ")

    raw_words = paragraph.split()
    cleaned_words = [w.strip(".,!?;:\"'()[]{}") for w in raw_words if w.strip(".,!?;:\"'()[]{}")]
    sentences = [s.strip() for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper_cnt = sum(1 for c in paragraph if c.isupper())
    lower_cnt = sum(1 for c in paragraph if c.islower())
    digit_cnt = sum(1 for c in paragraph if c.isdigit())
    space_cnt = sum(1 for c in paragraph if c.isspace())
    symbol_cnt = sum(1 for c in paragraph if not c.isalnum() and not c.isspace())

    palindromes = [w for w in cleaned_words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in cleaned_words]

    score, failed = audit_password(password)

    print("\n--- Text Forensics Report ---")
    print(f"Words: {len(cleaned_words)} | Sentences: {len(sentences)}")
    print(
        f"Chars -> Upper: {upper_cnt}, Lower: {lower_cnt}, Digits: {digit_cnt}, "
        f"Symbols: {symbol_cnt}, Spaces: {space_cnt}"
    )
    print(f"Palindromes: {palindromes}")
    print(f"Reversed words: {reversed_words}")
    print(f"Masked preview: {mask_contact(paragraph)}")
    print(f"Password Score: {score}/5 | Failed rules: {failed if failed else 'None'}")


if __name__ == "__main__":
    main()