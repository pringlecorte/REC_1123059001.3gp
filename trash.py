## the truest game trailer

list = [1, 2, 3, 4, 5, 6, 7, 8, 'me', 10, 11, 12, 13]


if list.index('me') >= 8:
    list = list[list.index('me') + 1:] + list[:list.index('me') + 1]
print(list)
