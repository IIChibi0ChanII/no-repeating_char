def not_repeated(a):
    if not a:
        return []
    dic = {}
    not_repeated_list = []
    a = sorted(a)
    for i in a:
        dic[i] = 0
    for i in a:
        dic[i] += 1
    for k in dic:
        if dic[k] == 1:
            not_repeated_list.append(k)
    return not_repeated_list

print(not_repeated("frequenccy"))