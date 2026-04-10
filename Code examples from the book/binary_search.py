def binary_search(sorted_list: list[int], digit: int) -> int | None:
    '''Function find out element - integer in sorted list of integers.
       If there are no the finding integer in the list - return None,
       else - return the INDEX of the digit in the list.
    '''
    low = 0
    high = len(sorted_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_list[mid] == digit:
            return mid
        elif sorted_list[mid] < digit:
            low = mid + 1
        else:
            high = mid - 1
    return None


if __name__ == '__main__':
    sorted_list = [i for i in range(100) if i % 2 == 0 and i % 3 == 0]
    print(sorted_list[8])
    digits = [-1, 0, 1, 6, 96, 100, 101, 48, 22] 
    
    for digit in digits:
        res = binary_search(sorted_list, digit)
        answ = 'is' if res is not None else 'is not'
        
        if res is not None:
            print(f'Digit {digit} {answ} in the list. '
                  f'Index in the list is {res}.')
        else:
            print(f'Digit {digit} {answ} in the list.')