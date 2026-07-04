def selection_sort(lst):
    n = len(lst)

    for epoch in range(n-1):
        min_idx = epoch
        for idx in range(epoch+1, n):
            if lst[idx] < lst[min_idx]:
                min_idx = idx
            lst[epoch], lst[min_idx] = lst[min_idx], lst[epoch]
    return lst

lst = [5, 4, 3, 2, 1]
print(selection_sort(lst))
