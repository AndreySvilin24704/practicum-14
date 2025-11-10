def task_2():
    """
    function that removes '3' from the list
    Return-None
    """
    string = str(input())
    fst_list = list(map(int, string.split()))
    fst_list.remove(3)
    print(fst_list)
task_2()