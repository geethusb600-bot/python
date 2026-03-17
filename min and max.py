list_ = [21,12.2,87,8,23.2,-6,-23,27,2]

def minmax():
    min_value = list_[0]
    max_value = list_[0]

    for i in list_:
        if min_value > i:
            min_value = i
        
        if max_value < i:
            max_value = i
        
    print('min value',min_value)
    print('max value',max_value)

minmax()
 