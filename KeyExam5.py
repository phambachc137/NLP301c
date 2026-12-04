"""NLP301c Exam 5 practice environment.

Run with: python Exam5_Practice.py
Implement the four functions, then choose 5 to compare with the examples.
This practice file uses only Python's standard library.
"""

import nltk
from nltk.tokenize import word_tokenize, sent_tokenize

def count_word_frequency(text):
    """Q1: Count words without regard to case; return keys alphabetically."""
    text = word_tokenize(text)
    count_word ={}
    for word in text:
        word = word.lower()
        if word in count_word:
            count_word[word]+=1
        else:
            count_word[word]=1
    return count_word

def extract_unique_long_words(text):
    """Q2: Return unique words longer than 5 characters in first-seen order.

    Compare words without regard to case and return them in lowercase.
    """
    text = word_tokenize(text)
    long_word=[]
    for word in text:
        if len(word)>5 and word not in long_word:
            long_word.append(word)
    return long_word



def extract_alphanumeric_words_with_digits(text):
    """Q3: Return whitespace-separated alphanumeric words containing digits.

    Keep the words in the order they appear. Tokens containing punctuation
    are not valid words.
    """
    # TODO: Write your code here.
    raise NotImplementedError("Implement extract_alphanumeric_words_with_digits")


def is_isogram(text):
    """Q4: Return whether no alphabetic letter repeats, ignoring case."""
    # TODO: Write your code here.
    raise NotImplementedError("Implement is_isogram")


def run_examples():
    """Run the sample inputs from exam5.pdf."""
    examples = [
        (
            "Question 1",
            lambda: count_word_frequency("Cat dog cat Bird DOG bird dog"),
            {"bird": 2, "cat": 2, "dog": 3},
        ),
        (
            "Question 2",
            lambda: extract_unique_long_words(
                "machine learning is fun and machine learning improves skills"
            ),
            ["machine", "learning", "improves", "skills"],
        ),
        (
            "Question 3",
            lambda: extract_alphanumeric_words_with_digits(
                "I bought 2apples and 3bananas but item#4 was missing"
            ),
            ["2apples", "3bananas"],
        ),
        ("Question 4a", lambda: is_isogram("learning"), False),
        ("Question 4b", lambda: is_isogram("lamp"), True),
    ]

    for name, function, expected in examples:
        try:
            actual = function()
        except NotImplementedError as error:
            print(f"{name}: NOT IMPLEMENTED ({error})")
        else:
            status = "PASS" if actual == expected else "FAIL"
            print(f"{name}: {status} | actual={actual!r} | expected={expected!r}")


def show_instructions():
    print("\nEXAM 5 PRACTICE INSTRUCTIONS")
    print("1. Count each word case-insensitively and return a dictionary whose")
    print("   lowercase word keys are sorted alphabetically.")
    print("2. Return words longer than 5 characters, without duplicates, in")
    print("   first-appearance order. Compare case-insensitively.")
    print("3. Return whitespace-separated words that use only letters and digits")
    print("   and contain at least one digit, in appearance order.")
    print("4. Return True if no alphabetic letter repeats, ignoring case and")
    print("   non-alphabetic characters.")
    print("\nWrite your solutions in the four functions above.")
    print("Choose 5 to run the sample examples.\n")


def main():
    print("NLP301c EXAM 5 PRACTICE")

    while True:
        print("\n1. Count word frequency")
        print("2. Extract unique words longer than 5 characters")
        print("3. Extract alphanumeric words containing digits")
        print("4. Check whether text is an isogram")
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
                "2": extract_unique_long_words,
                "3": extract_alphanumeric_words_with_digits,
                "4": is_isogram,
            }
            try:
                print("Output:", functions[choice](text))
            except NotImplementedError as error:
                print("This question is not implemented yet:", error)
        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
