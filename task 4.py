import re
def task_4():
    """
    function that creates a list of unique words without special symbols
    Return-None
    """
    string = str(input())
    created_list = re.findall(r"\b[А-Яа-яA-Za-zЁё]+\b", string)
    snd_list=[]
    for elem in created_list:
        word = elem.lower()
        if word not in snd_list:
            snd_list.append(word)
    print(snd_list)
task_4()