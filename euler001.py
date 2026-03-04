def sum_up_to_limit(factor, limit):
    limit = limit -1
    L  = limit - limit%factor
    return L*(L+factor)//(2*factor)


t = int(input().strip())
if 1<=t<=10**5:
    cases = []
    for _ in range(t):
        n = int(input().strip())
        cases.append(n)


    for n in cases:
        if 1 <= n <= 10**9:
            total_sum = (sum_up_to_limit(3, n)
                         + sum_up_to_limit(5,n) -
                         sum_up_to_limit(15, n))
            print(total_sum)




