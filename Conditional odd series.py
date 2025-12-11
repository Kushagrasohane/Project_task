def conditional_series(a):
    limit = a if a % 2 != 0 else a - 1
    series = []
    for i in range(limit):
        value = 1 + 2*i
        if value <= limit:
            series.append(value)
    return series


def main():
    a = int(input("Enter a number: "))
    result = conditional_series(a)
    print(*result, sep=", ")


if __name__ == "__main__":
    main()
