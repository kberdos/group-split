from split import calculate_split


def main():
    t = ["0,1,10", "1, 0,10", "0,1,15.58", "2,1,18.21", "1,2,9", "2,0,2", "0,1,6", "1,2,4", "2,1,5"]
    n = 3
    s = calculate_split(n, t)
    print(s)


if __name__ == '__main__':
    main()
