"""NLP301c Exam 1 practice copy.

Run with: python Exam1_Practice.py
Implement the four functions, then choose 5 to compare with the examples.
"""

import re

try:
    from nltk.tokenize import sent_tokenize
except ImportError:
    # Fallback so the practice menu can open before NLTK is installed.
    def sent_tokenize(text):
        return re.split(r"(?<=[.!?])\s+", text.strip()) if text.strip() else []


POSITIVE_WORDS = ["good", "great", "excellent", "amazing", "fantastic"]


def extract_emails(text):
    """Q1: Return all email addresses from text in their order of appearance."""
    # TODO: Write your code here.
    raise NotImplementedError("Implement extract_emails")


def extract_positive_words(text):
    """Q2: Return unique positive words, ignoring case and preserving first appearance order."""
    # TODO: Write your code here.
    raise NotImplementedError("Implement extract_positive_words")


def extract_capitalized_words(text):
    """Q3: Return words that start with an uppercase letter and contain only letters."""
    # TODO: Write your code here.
    raise NotImplementedError("Implement extract_capitalized_words")


def has_repeated_question(text):
    """Q4: Return True if the same question occurs more than once, ignoring case."""
    # TODO: Write your code here.
    raise NotImplementedError("Implement has_repeated_question")


def run_examples():
    examples = [
        (
            "Question 1",
            lambda: extract_emails(
                "Please contact us at support@fpt.com or admin@khoahoc.org for assistance"
            ),
            ["support@fpt.com", "admin@khoahoc.org"],
        ),
        (
            "Question 2",
            lambda: extract_positive_words(
                "The movie was amazing and the acting was excellent. Amazing story"
            ),
            ["amazing", "excellent"],
        ),
        (
            "Question 3",
            lambda: extract_capitalized_words(
                "Apple announces new AI System in California"
            ),
            ["Apple", "System", "California"],
        ),
        (
            "Question 4",
            lambda: has_repeated_question(
                "Where is the library? What time does it open? Where is the library?"
            ),
            True,
        ),
        (
            "Question 4 (no repeat)",
            lambda: has_repeated_question("How are you? What is your name?"),
            False,
        ),
    ]

    for name, function, expected in examples:
        try:
            actual = function()
        except NotImplementedError as error:
            print(f"{name}: CHUA LAM ({error})")
        else:
            status = "PASS" if actual == expected else "FAIL"
            print(f"{name}: {status} | actual={actual!r} | expected={expected!r}")


def show_instructions():
    print("\nHUONG DAN BAI TAP")
    print("1. Email: co '@', co it nhat mot '.' sau '@', giu thu tu xuat hien.")
    print("2. Tu tich cuc: khong phan biet hoa/thuong, khong lap, giu thu tu.")
    print("   Danh sach: " + ", ".join(POSITIVE_WORDS))
    print("3. Tu viet hoa: bat dau bang chu hoa, cac ky tu con lai la chu cai.")
    print("4. Cau hoi lap: cung mot cau ket thuc bang '?', khong phan biet hoa/thuong.")
    print("\nHay viet code trong cac ham extract_* / has_repeated_question.")
    print("Chon 5 de chay cac vi du sau khi ban da viet xong.\n")


def main():
    print("NLP301c EXAM 1 PRACTICE")

    while True:
        print("\n1. Extract email addresses")
        print("2. Extract unique positive words")
        print("3. Extract capitalized words")
        print("4. Detect repeated questions")
        print("5. Run examples")
        print("6. Show exercise instructions")
        print("0. Quit")

        choice = input("Choose a question (0-6): ").strip()

        if choice == "0":
            print("Good luck with your practice!")
            break
        elif choice == "5":
            run_examples()
        elif choice == "6":
            show_instructions()
        elif choice in {"1", "2", "3", "4"}:
            text = input("Input text: ")
            functions = {
                "1": extract_emails,
                "2": extract_positive_words,
                "3": extract_capitalized_words,
                "4": has_repeated_question,
            }
            try:
                print("Output:", functions[choice](text))
            except NotImplementedError as error:
                print("Bai nay chua duoc cai dat:", error)
        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
