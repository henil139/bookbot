import stats
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents
    
def sort_on(items):
    return items[1]

def print_bookdetail(num_words, freq):
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for key,value in freq:
        print(key + ": " + str(value))

def main():
    if(len(sys.argv) != 2):
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]
    book = get_book_text(path)
    num_words = stats.get_num_words(book)
    freq = stats.get_char_freq(book)
    sorted_freq = sorted(freq.items(), reverse=True,key=sort_on)
    print_bookdetail(num_words, sorted_freq)
main()

