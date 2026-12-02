"""NLP301c Exam 4 practice environment.

Run with: python Exam4_Practice.py
Implement the four functions, then choose 5 to compare with the examples.
This practice file uses only Python's standard library.
"""


def count_lowercase_words(text):
    """Q1: Count words written entirely in lowercase letters."""
    # TODO: Write your code here.
    raise NotImplementedError("Implement count_lowercase_words")


def remove_consecutive_duplicates(text):
    """Q2: Remove consecutive duplicate characters, preserving case."""
    # TODO: Write your code here.
    raise NotImplementedError("Implement remove_consecutive_duplicates")


def extract_job_titles(text):
    """Q3: Return valid job titles in the order they appear.

    A valid title starts with an uppercase letter, contains only letters and
    spaces, and has at least two words.
    """
    # TODO: Write your code here.
    raise NotImplementedError("Implement extract_job_titles")


def longest_word_per_sentence(text):
    """Q4: Return the longest word from each sentence.

    Sentences end with '.', '!' or '?'. Ignore punctuation. If there is a tie,
    keep the first longest word in that sentence.
    """
    # TODO: Write your code here.
    raise NotImplementedError("Implement longest_word_per_sentence")


def run_examples():
    """Run the sample inputs from exam4.pdf."""
    examples = [
        (
            "Question 1",
            lambda: count_lowercase_words(
                "This product is amazing and works Perfectly."
            ),
            5,
        ),
        (
            "Question 2",
            lambda: remove_consecutive_duplicates("heyyy!!! I loooove NLP"),
            "hey! I love NLP",
        ),
        (
            "Question 3",
            lambda: extract_job_titles(
                "We are hiring Data Scientist and Software Engineer. "
                "Join our team as a Junior Developer!"
            ),
            ["Data Scientist", "Software Engineer", "Junior Developer"],
        ),
        (
            "Question 4",
            lambda: longest_word_per_sentence(
                "Al is transforming industries. NLP is very powerful!"
            ),
            ["transforming", "powerful"],
        ),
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
    print("\nEXAM 4 PRACTICE INSTRUCTIONS")
    print("1. Count words written entirely in lowercase letters.")
    print("2. Remove repeated adjacent characters; the check is case-sensitive.")
    print("3. A job title starts uppercase, uses only letters/spaces, and has")
    print("   at least two words. Return titles in appearance order.")
    print("4. Split sentences at '.', '!' or '?'; ignore punctuation and return")
    print("   the first longest word from each sentence.")
    print("\nWrite your solutions in the four functions above.")
    print("Choose 5 to run the sample examples.\n")


def main():
    print("NLP301c EXAM 4 PRACTICE")

    while True:
        print("\n1. Count lowercase words")
        print("2. Remove consecutive duplicate characters")
        print("3. Extract job titles")
        print("4. Find the longest word in each sentence")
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
                "1": count_lowercase_words,
                "2": remove_consecutive_duplicates,
                "3": extract_job_titles,
                "4": longest_word_per_sentence,
            }
            try:
                print("Output:", functions[choice](text))
            except NotImplementedError as error:
                print("This question is not implemented yet:", error)
        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
