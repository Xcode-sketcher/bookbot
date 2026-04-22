from stats import get_num_words, get_book_text, count_words_in_book, sort_char_counts
import sys

def main():
    if (len(sys.argv) < 2):
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    text = get_book_text(sys.argv[1])
    num_words = get_num_words(text)
    word_counts = count_words_in_book(text)
    sorted_counts = sort_char_counts(word_counts)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing a book found at {sys.argv[1]}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in sorted_counts:
        print(f"{item['char']}: {item['count']}")
    print("============= END ===============")

main()