
from stats import get_num_words
from stats import count_all_chars, dict_to_sorted_list

def main():
    
    print("Found")
    num_words = get_num_words("books/frankenstein.txt")
    print(f"Found {num_words} total words in document")

    with open("books/frankenstein.txt") as f:
        file_contents = f.read()
    print(dict_to_sorted_list(count_all_chars(file_contents)))
main()