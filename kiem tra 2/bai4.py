def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
def tachso(n):
    n=n%10
    i=n//10
    s=n+i
    return s
n=int(input('n='))
a=list(map(int,input().split()))
b=[]
c=[]
s=0
if 2<n<100:
    for i in a:
        if ktnt(i):
            print(i,end=' ')
    print()
    for i in a:
        n=i%10
        j=i//10
        s=n+j
        if ktnt(i):
            if ktnt(s):
                print(i,end=' ')
    import math

    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                return False
        return True

    def find_nearest_primes(n_values):
        primes = []
        for n in n_values:
            prime_1 = None
            prime_2 = None
        
            # Tìm hai số nguyên tố gần nhất với n
            i = 1
            while True:
                if is_prime(n - i):
                    prime_1 = n - i
                    break
                elif is_prime(n + i):
                    prime_1 = n + i
                    break
                else:
                    i += 1
        
            j = 2
            while True:
                if is_prime(n - j):
                    prime_2 = n - j
                    break
                elif is_prime(n + j) and (n + j) != prime_1:
                    prime_2 = n + j
                    break 
                else:
                    j += 1
        
        # Chọn số lớn hơn trong hai số nguyên tố gần nhất và thêm vào danh sách primes.
            primes.append(max(prime_1, prime_2))
    
        return primes

# Ví dụ sử dụng hàm find_nearest_primes với các giá trị ai từ a1 đến an.
b = find_nearest_primes(a)
print(b)
