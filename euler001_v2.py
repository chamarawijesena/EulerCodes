n = 10

def sum_up_to_limit(factor, limit, sign):
    limit = limit -1
    L  = limit - limit%factor
    if sign:
        return int(L*(L+factor)/(2*factor))
    else:
        return -int(L*(L+factor)/(2*factor))



a =sum_up_to_limit(3, n, False)
b =sum_up_to_limit(3, n, True)

print(a, b)