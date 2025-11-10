def task_5():
    """
    function that counts average value of inputed numbers
    Return-None
    """
    string = str(input())
    fst_list = list(map(int, string.split()))
    sum_value = sum(num for num in fst_list)
    print(sum_value/len(fst_list))
task_5()