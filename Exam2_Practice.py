"""NLP301c Exam 2 practice copy.

Run with: python Exam2_Practice.py
Implement the four functions, then choose 5 to compare with the examples.
"""

import re

try:
    from nltk.tokenize import sent_tokenize, word_tokenize
    NLTK_AVAILABLE = True
except ImportError:
    sent_tokenize = None
    word_tokenize = None
    NLTK_AVAILABLE = False


STOPWORDS = {"the", "is", "and", "in", "on", "at", "to", "a", "an"}


def count_word_frequency(text):
    """Q1: Count words, ignoring case and punctuation; sort dictionary keys."""
    # TODO: Write your code here.
    raise NotImplementedError("Implement count_word_frequency")


def extract_usernames(text):
    """Q2: Return distinct usernames without @, in first-appearance order."""
    usernames =[]
    for sentence in text.split('.'):
        names = re.findall(r'@([A-Za-z0-9]+)', sentence) # trong số các sentence thì lọc ra các names
        if names not in usernames:
            usernames.extend(names)
    return list(set(usernames))


def is_spam(text):
    """Q3: Return True if any word appears more than three times."""
    # TODO: Write your code here.
    raise NotImplementedError("Implement is_spam")


def extract_keywords(text):
    """Q4: Lowercase text, remove punctuation and stopwords, preserve word order."""
    # TODO: Write your code here.
    raise NotImplementedError("Implement extract_keywords")


def run_examples():
    examples = [
        (
            "Question 1",
            lambda: count_word_frequency(
                "This phone is great! This phone is fast, and this phone is reliable."
            ),
            {
                "and": 1,
                "fast": 1,
                "great": 1,
                "is": 3,
                "phone": 3,
                "reliable": 1,
                "this": 3,
            },
        ),
        (
            "Question 2",
            lambda: extract_usernames(
                "Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."
            ),
            ["alice", "bob"],
        ),
        (
            "Question 3 (spam)",
            lambda: is_spam("Buy now buy now buy now buy now amazing deal"),
            True,
        ),
        (
            "Question 3 (not spam)",
            lambda: is_spam("I love learning natural language processing"),
            False,
        ),
        (
            "Question 4",
            lambda: extract_keywords(
                "AI is transforming the world and creating opportunities in technology"
            ),
            ["ai", "transforming", "world", "creating", "opportunities", "technology"],
        ),
        (
            "Question 4 (second example)",
            lambda: extract_keywords(
                "The students are working on a project in natural language processing"
            ),
            ["students", "are", "working", "project", "natural", "language", "processing"],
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
    print("\nHUONG DAN EXAM 2")
    print("1. Dem tu: khong phan biet hoa/thuong, bo dau cau, sap xep key A-Z.")
    print("2. Username: bat dau bang @, sau @ chi co chu va so; bo @, khong lap.")
    print("3. Spam: True neu co bat ky tu nao xuat hien hon 3 lan.")
    print("4. Keywords: chu thuong, bo dau cau va stopwords, giu thu tu con lai.")
    print("   Stopwords: " + ", ".join(sorted(STOPWORDS)))
    print("\nViet code trong cac ham TODO. Chon 5 de chay vi du.\n")


def main():
    print("NLP301c EXAM 2 PRACTICE")
    if not NLTK_AVAILABLE:
        print("NLTK is not installed. Install it with: python -m pip install nltk")

    while True:
        print("\n1. Count word frequency")
        print("2. Extract distinct usernames")
        print("3. Detect spam")
        print("4. Extract keywords")
        print("5. Run examples")
        print("6. Show instructions")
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
                "1": count_word_frequency,
                "2": extract_usernames,
                "3": is_spam,
                "4": extract_keywords,
            }
            try:
                print("Output:", functions[choice](text))
            except NotImplementedError as error:
                print("Bai nay chua duoc cai dat:", error)
        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
