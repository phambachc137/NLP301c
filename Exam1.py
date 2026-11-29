"""NLP301c practice: write the four functions, then check your work in the menu.

Run with: python practice.py

The tasks follow paper.pdf. Each function is intentionally left unfinished so
you can implement it yourself. Option 5 runs the examples after you code them.
"""

import re
import nltk
from nltk.tokenize import sent_tokenize

POSITIVE_WORDS = ["good", "great", "excellent", "amazing", "fantastic"]


def extract_emails(text):
    """Q1: Return email addresses in order of appearance.

    Rules from the paper:
    - An email contains '@'.
    - At least one '.' appears after '@'.
    - Keep the order in which addresses occur.
    """
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return re.findall(email_pattern, text)

def extract_positive_words(text):
    """Q2: Return unique positive words found in a movie review.

    Ignore case, do not return duplicates, and preserve first appearance order.
    Use the POSITIVE_WORDS list above.
    """
    sentences = sent_tokenize(text)
    positive_words_found = []
    for sentence in sentences:
        words = re.findall(r'\b\w+\b', sentence.lower())
        for word in words:
            if word in POSITIVE_WORDS:
                positive_words_found.append(word)
    unique_positive_words = list(dict.fromkeys(positive_words_found))  # Preserve order and remove duplicates
    return unique_positive_words


def extract_capitalized_words(text):
    """Q3: Return capitalized words from a news headline.

    A word starts with an uppercase letter; all remaining characters must be
    letters. Preserve the order of appearance.
    """
    capitalized_words = []
    sentences = sent_tokenize(text)
    for sentence in sentences:
        words =re.findall(r'\b[A-Z][a-zA-Z]*\b', sentence)
        capitalized_words.extend(words)
        return capitalized_words
    raise NotImplementedError("Implement extract_capitalized_words")


def has_repeated_question(text):
    """Q4: Return whether the conversation repeats a question.

    A question is a sentence ending in '?'. Compare questions without regard
    to case. Return True as soon as the same question occurs more than once.
    """
    sentences = sent_tokenize(text)
    questions = []
    for sentence in sentences:
        if sentence.endswith("?"):
            questions.append(sentence.lower())
    return len(questions) != len(set(questions)) 
#a =[a,b,c] => set(a) = [a,b] =>len(set(a)) =2. Nó loại những phần tử đã xuất hiện


def run_examples():
    """Run the paper's examples and show which exercises still need work."""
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
            # The written rule says uppercase words qualify, so AI is included.
            # The sample output in paper.pdf omits AI, despite that rule.
            ["Apple", "AI", "System", "California"],
        ),
        (
            "Question 4",
            lambda: has_repeated_question(
                "Where is the library? What time does it open? WHERE IS THE LIBRARY?"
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
    print("NLP301c PRACTICE - Regex and text processing")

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
            function = functions[choice]
            try:
                print("Output:", function(text))
            except NotImplementedError as error:
                print("Bai nay chua duoc cai dat:", error)
        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
