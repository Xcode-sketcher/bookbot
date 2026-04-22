def get_num_words(text):
    words = text.split()
    return len(words)

def get_book_text(filepath):
    with open(filepath) as f:
        text = f.read()
    return text

def count_words_in_book(text):
    text = text.lower()

    words = text.split()
    char_counts = {}

    for word in words:
        for char in word:
            if char in char_counts:
                char_counts[char] += 1
            else:
                char_counts[char] = 1
    return char_counts
    