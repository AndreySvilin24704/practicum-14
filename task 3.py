import re
def task_3():
    """
    function that creates a list of words without special symbols
    Return-None
    """
    string = str(input())
    created_list = re.findall(r"\b[А-Яа-яA-Za-zЁё]+\b", string)
    print(created_list)
task_3()