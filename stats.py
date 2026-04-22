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
    
def sort_char_counts(char_counts):
    char_list = []
    for char, num in char_counts.items():
        if char.isalpha():
            char_list.append({"char": char, "count": num})

    char_list.sort(key=lambda item: item["count"], reverse=True)
    return char_list