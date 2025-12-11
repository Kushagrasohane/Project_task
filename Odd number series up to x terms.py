def generate_series(a):
    series = []
    for i in range(a):
        series.append(1 + 2*i)
    return series


def main():
    a = int(input("Enter a number: "))
    result = generate_series(a)
    print(*result, sep=", ")


if __name__ == "__main__":
    main()
