def get_num_words(txt):
    words = txt.split()
    return len(words)

def get_num_char(txt):
    char = {}
    for letter in txt.lower():
        if letter in char:
            char[letter] += 1
        else:
            char[letter] = 1
    return char

def sort_cahr_dict(dict):
    sorted_list = []
    for key in dict:
        sorted_list.append({"char":key,"num":dict[key]})

    sorted_list.sort(reverse=True,key=sort_on)
    return sorted_list

def sort_on(items):
    return items["num"]