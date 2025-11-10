def task_8(s):
    """
    function that converts a string to a list of characters,
    sorts the list, converts the list back to a string, and returns the resulting string.
    Return-list
    """
    char_list = list(s)
    char_list.sort()
    sorted = ''.join(char_list)
    
    return sorted
string = str(input())
print(task_8(string))