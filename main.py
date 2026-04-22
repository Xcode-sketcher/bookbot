from stats import get_num_words, get_book_text


def main():
    text = get_book_text("./books/frankenstein.txt")
    num_words = get_num_words(text)
    print(f"Found {num_words} total words")

main()