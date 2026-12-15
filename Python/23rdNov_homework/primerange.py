from primenumber import primenumber

def all_prime_numbers(n):
    l = []
    for i in range(2, n + 1):
        if primenumber(i):
            l.append(i)
    return l
# End of the function

if __name__ == "__main__":
    n = int(input("Enter a number: "))
    a = all_prime_numbers(n)

    print("Prime numbers:", a)
    print("Number of prime numbers:", len(a))