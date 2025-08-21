

def get_num_words(text):
    return len(text.split())
    
def get_chars_dict(string):
    lower_string = string.lower()

    dict = {}
    for char in list(lower_string):
        if char in dict.keys():
            dict[char] += 1    
        else:
            dict[char] = 1
    return dict


def chars_dict_to_sorted_list(unsorted_dict):
    char_list = []
    for char, count in unsorted_dict.items():
        char_list.append({"char": char, "num": count})
    char_list.sort(key=lambda x: x["num"])
    return char_list
