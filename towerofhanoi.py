def hanoi(n, src, aux, dst):
    if n == 1:
        print(src, "→", dst)
        return
    hanoi(n - 1, src, dst, aux)
    print(src, "→", dst)
    hanoi(n - 1, aux, src, dst)


n = int(input("Enter number of disks: "))
print("\nMoves:")
hanoi(n, "A", "B", "C")
