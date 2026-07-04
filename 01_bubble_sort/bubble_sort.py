def bubble_sort(lst):
    n = len(lst)

    for epoch in range(n - 1):
        for idx in range(n - epoch - 1):
            if lst[idx] > lst[idx+1]:
                lst[idx], lst[idx+1] = lst[idx+1], lst[idx]
    return lst


lst = [5, 4, 3, 2, 1]
print(bubble_sort(lst))