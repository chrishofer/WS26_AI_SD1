def duplikate(zahlen: list[list[int]]) -> list[bool]:
    dup = []

    for i in range(len(zahlen)):
        teilliste_als_set = set(zahlen[i])

        if len(zahlen[i]) == len(teilliste_als_set):
            dup.append(False)
        else:
            dup.append(True)

    return dup


def duplikate_v2(zahlen: list[list[int]]) -> list[bool]:
    dup = []

    for teilliste in zahlen:
        teilliste_als_set = set(teilliste)

        if len(teilliste) == len(teilliste_als_set):
            dup.append(False)
        else:
            dup.append(True)

    return dup


if __name__ == '__main__':
    zahlen = [[1, 2, 3], [1, 1], [4, 5, 6], [7, 7, 7]]

    print(duplikate(zahlen))
    print(duplikate_v2(zahlen))
