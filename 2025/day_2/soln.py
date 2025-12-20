import re


def part_1(data):
    pat = re.compile(r"^(\d+?)\1$")
    sum = 0
    for range in data:
        for i in range:
            if pat.match(str(i)) is not None:
                sum += i
    return sum


def part_2(data):
    pat = re.compile(r"^(\d+?)\1+?$")
    sum = 0
    for range in data:
        for i in range:
            if pat.match(str(i)) is not None:
                sum += i
    return sum

def main():
    data = [
        range(*map(int, x.split("-"))) for x in open("input").read().strip().split(",")
    ]
    print(part_1(data))
    print(part_2(data))

if __name__ == "__main__":
    main()
