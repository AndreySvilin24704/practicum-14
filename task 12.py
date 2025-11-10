def count_holes_letters(s):
    """
    counts amount of holed letters
    Return-int
    """
    holes_letters = set("abdegopq")
    count = 0
    for let in s:
        if let.isalpha() and  let in holes_letters:
            count += 1
    return count
def count_no_holes_letters(s):
    """
    counts amount of unholed letters
    Return-int
    """
    holes_letters = set("abdegopq")
    count = 0
    for let in s:
        if let.isalpha() and let not in holes_letters:
            count += 1
    return count
def words_with_holes(s, min_holes=2):
    """
    returns the desired list of words
    Return-list
    """
    holes_letters = set("abdegopq")
    words_list = s.split()
    result = []
    for word in words_list:
        count = 0
        for let in word:
            if let in holes_letters:
                count += 1
        if count >= min_holes:
            result.append(word)

    return result
text = input()
holes_count = count_holes_letters(text)
no_holes_count = count_no_holes_letters(text)
print(holes_count)
print(no_holes_count)
word_list = words_with_holes(text)
print(word_list)