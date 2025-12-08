from collections import defaultdict

def get_num_words(book):
    words = book.split()
    num_words = len(words)
    return num_words

def get_char_freq(book):
    freq = defaultdict(int)
    for ch in book.lower():
        freq[ch] += 1
    return freq

