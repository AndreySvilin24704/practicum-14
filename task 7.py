def task_7():
    """
    function that counts summ of even and odd numbers
    Return-None
    """
    string = str(input())
    fst_list = list(map(int, string.split()))
    sum_odd = 0
    sum_even = 0
    for num in fst_list:
        if num %2 == 0:
            sum_even+=num
        else:
            sum_odd+=num
    print('Сумма четных-', sum_even)
    print('Сумма нечетных-', sum_odd)
task_7()