def task_6():
    """
    function that give back a list of dividers
    Return-list
    """
    number = int(input())
    div=[]
    for num in range(1, abs(number)+1):
        if number % num == 0:
            div.append(num)
            div.append(-num)
    return div
    
print(task_6())