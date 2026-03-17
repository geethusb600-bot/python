list_ = ['rat', 'dog', 'rat', 'cat', 'dog', 'cow', 'zibra']
uniques = []
duplicates = []

def animals():
    for i in list_:
        if i not in uniques:
            uniques.append(i)
        else:
            duplicates.append(i)
    print(uniques)
    print(duplicates)

animals()