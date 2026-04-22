def get_num_words(text):
    words = text.split()
    return len(words)

def get_book_text(filepath):
    with open(filepath) as f:
        text = f.read()
    return text