word_list = 'write code to initialize an array and process a list of words'
words = word_list.split()
count =0
unique_char=['u','e','a','o','i']
vowels = 0
for word in words:
    for char in word:
        if char in unique_char:
            vowels += 1
    count += 1
print(count, vowels)

text = 'a text and a vocabulary'
vocab = 'a vocabulary'
text_words = text.split()
vocab_words = vocab.split()
for word in text_words and vocab_words:
    if word in vocab_words and text_words:
        print(word)


text ="Please contact us at support@fpt.com or admin@khoahoc.org for assistance"
for word in text.split():
    if "@" in word and '.' in word.split('@')[-1]:
        print(word)