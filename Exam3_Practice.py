"""NLP301c Exam 3 practice environment.

Run with: python Exam3_Practice.py
Write your solutions in the four functions, then choose 5 to check the examples.
"""
# sent_tokenize: tách từng câu văn
# word_tokenize: tách từng từ trong câu văn
import re
from nltk.tokenize import sent_tokenize, word_tokenize 



def clean_system_log(text):
    """Q1: Remove every digit and normalize spaces in a system log message."""
    # Remove all digits
    for char in text:
        if char.isdigit():
            text = text.replace(char, "")
    return text

    # Normalize spaces
    
            


def count_unique_bigrams(text):
    """Q2: Return the number of unique adjacent two-word sequences."""
    words = word_tokenize(text)
    biggrams = set()
    for i in  range(len(words) - 1):
        bigram = (words[i], words[i + 1])
        biggrams.add(bigram)
    return len(biggrams)


def extract_forum_tags(text):
    """Q3: Return valid $tags in order; each tag has letters only after '$'."""
    tags = []

    for part in text.split("$")[1:]:
        tag = ""

        for char in part:
            if not char.isalpha():
                break
            tag += char

        # Bỏ qua nếu sau tag còn số hoặc dấu _
        if tag and (
            len(tag) == len(part)
            or (not part[len(tag)].isalnum() and part[len(tag)] != "_")
        ):
            tags.append("$" + tag)
    return tags

        



def same_word_frequency(text1, text2):
    """Q4: Compare two texts by word frequencies, ignoring case and punctuation."""
    text1 = word_tokenize(text1.lower())
    text2 = word_tokenize(text2.lower())
    a =[text1]
    for word in text2:
        if word not in text1:
            return False
    for word in text1:
        if word not in text2:
            return False
    return True




def run_examples():
    """Run the sample inputs from exam3.pdf."""
    examples = [
        (
            "Question 1",
            lambda: clean_system_log("Error404 occurred at 10:45 on server123"),
            "Error occurred at : on server",
        ),
        (
            "Question 2",
            lambda: count_unique_bigrams(
                "smart phone with smart features and smart design"
            ),
            7,
        ),
        (
            "Question 3",
            lambda: extract_forum_tags(
                "Discussing $AI and $MachineLearning in 2025trendsand$DataScience!"
            ),
            ["$AI", "$MachineLearning", "$DataScience"],
        ),
        (
            "Question 4 (same word frequencies)",
            lambda: same_word_frequency(
                "AI will change the world", "the world will change AI"
            ),
            True,
        ),
        (
            "Question 4 (different word frequencies)",
            lambda: same_word_frequency("AI is powerful", "AI is very powerful"),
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
    print("\nHUONG DAN EXAM 3")
    print("1. Xoa tat ca chu so, sau do gom nhieu khoang trang thanh mot.")
    print("2. Bigram la cap hai tu lien tiep; dem so cap khac nhau.")
    print("3. Tag bat dau bang '$', phan sau chi gom chu cai.")
    print("4. So sanh tan suat tu; bo qua hoa/thuong, dau cau va thu tu tu.")
    print("\nViet code trong cac ham TODO. Chon 5 de chay cac vi du.\n")


def main():
    print("NLP301c EXAM 3 PRACTICE")

    while True:
        print("\n1. Clean system log")
        print("2. Count unique bigrams")
        print("3. Extract forum tags")
        print("4. Compare word frequencies")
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
        elif choice in {"1", "2", "3"}:
            text = input("Input text: ")
            functions = {
                "1": clean_system_log,
                "2": count_unique_bigrams,
                "3": extract_forum_tags,
            }
            try:
                print("Output:", functions[choice](text))
            except NotImplementedError as error:
                print("Bai nay chua duoc cai dat:", error)
        elif choice == "4":
            text1 = input("First text: ")
            text2 = input("Second text: ")
            try:
                print("Output:", same_word_frequency(text1, text2))
            except NotImplementedError as error:
                print("Bai nay chua duoc cai dat:", error)
        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
