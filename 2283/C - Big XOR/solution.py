def solve():
    t = int(input())
 
    for _ in range(t):
        n = int(input())
 
        # XOR of numbers from 1 to n
        if n % 4 == 0:
            x = n
        elif n % 4 == 1:
            x = 1
        elif n % 4 == 2:
            x = n + 1
        else:
            x = 0
 
        L = n.bit_length() - 1
 
        k = (1 << (L + 1)) - 1
 
        # Choose target with matching popcount parity
        if (x.bit_count() % 2) == ((L + 1) % 2):
            target = 2 * k
        else:
            target = 2 * k + 1
 
        r = x ^ target
 
        ans = [0] * n
 
        # Determine which powers of 2 to double
        c = 0
        for j in range(L + 1):
            bit = (r >> j) & 1
            c ^= bit
 
            if c:
                ans[(1 << j) - 1] = 1
 
        print(*ans)
 
 
solve()