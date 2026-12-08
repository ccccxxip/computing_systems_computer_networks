def main():
    n = int(input())
    events = []
    for _ in range(n):
        start, end = map(int, input().split())
        events.append((start, 1))
        events.append((end + 1, -1))

    events.sort()

    cur = 0
    max_calls = 0
    best_time = 0

    for t, delta in events:
        cur += delta
        if cur > max_calls:
            max_calls = cur
            best_time = t

    print(best_time)


if __name__ == "__main__":
    main()
