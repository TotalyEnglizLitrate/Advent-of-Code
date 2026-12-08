data = [x.strip() for x in open("input").readlines()]

def part_1():
    beams = {data[0].find("S")}
    split = 0
    for i in range(1, len(data)):
        row = data[i]
        for beam in list(beams):
            if row[beam] == "^":
                beams.remove(beam)
                split += 1
                beams.add(beam - 1)
                beams.add(beam + 1)


    print(split)


def part_2():
    beams = {data[0].find("S"): 1}
    for i in range(1, len(data)):
        row = data[i]
        for beam in list(beams):
            if row[beam] == "^":
                total = beams.pop(beam)
                beams[beam - 1] = beams.get(beam - 1, 0) + total
                beams[beam + 1] = beams.get(beam + 1, 0) + total

    print(sum(beams.values()))

part_1()
part_2()
