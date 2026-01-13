path2 = r"/Users/p/Desktop/dev/adventOfCode2025/input2.txt"
path = r"/Users/p/Desktop/dev/adventOfCode2025/input.txt"
s = ""
lst = []
with open(path) as fd: 
	s = fd.read(); 
	lst = s.split("\n")  
if "" in lst: 
	lst.remove("")
print(lst)


"""

    for line in lines:
        line = line.strip()
        dir = line[0]
        val = int(line[1:])

        full, partial = divmod(val, 100)
        zero_count += full

        delta = -partial if dir == "L" else partial
        next_position = position + delta

        if position != 0:
            if dir == "L" and next_position <= 0:
                zero_count += 1
            elif dir == "R" and next_position >= 100:
                zero_count += 1

        position = next_position % 100

"""

total = 0
position: int = 50
zero_count: int = 0
for line in lst:
	line = line.strip()
	dir = line[0]
	val = int(line[1:])
	full, partial = divmod(val, 100)
	zero_count += full
	delta = -partial if dir == "L" else partial
	next_position = position + delta
	if position != 0:
		if dir == "L" and next_position <= 0:
			zero_count += 1
		elif dir == "R" and next_position >= 100:
			zero_count += 1

	position = next_position % 100
print(f"final count: {zero_count}")


