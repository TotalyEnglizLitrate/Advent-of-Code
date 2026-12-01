from math import prod


data = map(int, open("input").read().strip().split("\n"))

def main():
    count: dict[int, int] = {}
    for x in data:
        count[x] = count.get(x, 0) + 1

    sorted_counts = sorted(count.items(), key=lambda x: x[1], reverse=True)

    print(f"p1: {prod(x[0] for x in sorted_counts[:3])}")
    print(f"p1: {prod(x[0] for x in sorted_counts[-3:])}")

if __name__ == "__main__":
    main()

