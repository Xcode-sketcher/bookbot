from stats import get_num_words, get_book_text, count_words_in_book


def main():
    text = get_book_text("./books/frankenstein.txt")
    num_words = get_num_words(text)
    word_counts = count_words_in_book(text)

    print(f"Found {num_words} total words")
    print(word_counts)
main()