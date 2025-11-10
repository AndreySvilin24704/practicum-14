def task_1():
    """
    function that summarizes heighbors elements of the list
    Return-None
    
    """
    string = str(input())
    fst_list = list(map(int, string.split()))
    snd_list = []
    for num in range(8):
        sum_neigbors = fst_list[num] + fst_list[num+2]
        snd_list.append(sum_neigbors)
    print(snd_list)
task_1()