def perfectsquare(n):
    for i in range(1, (n//2)+1):
        if i*i == n:
            return True
    return False

if __name__ == "__main__":
    n = int(input("Enter a number: "))
    if perfectsquare(n):
        print("Perfect Square")
    else:
        print("Not a Perfect Square")