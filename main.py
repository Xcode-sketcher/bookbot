from stats import get_num_words, get_book_text, count_words_in_book, sort_char_counts


def main():
    text = get_book_text("./books/frankenstein.txt")
    num_words = get_num_words(text)
    word_counts = count_words_in_book(text)
    sorted_counts = sort_char_counts(word_counts)


    print("============ BOOKBOT ============")
    print(f"Analyzing a book found at ./books/frankenstein.txt")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in sorted_counts:
        print(f"{item['char']}: {item['count']}")
    print("============= END ===============")

main()