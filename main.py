import sys
from stats import get_num_words, get_num_char, sort_cahr_dict

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book = get_book_text(sys.argv[1])
    print(f"Found {get_num_words(book)} total words")
    char_counter = sort_cahr_dict(get_num_char(book))

    for entry in char_counter:
        if entry["char"].isalpha():
            print(f"{entry["char"]}: {entry["num"]}")

    print("============= END ===============")

def get_book_text(path):
    with open(path) as f:
        return f.read()

main()
