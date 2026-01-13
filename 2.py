path = r"/Users/p/Desktop/dev/adventOfCode2025/input2.txt"
s = ""
lst = []
with open(path) as fd: 
	s = fd.read(); 
	lst = s.split(",")  
if "" in lst: 
	lst.remove("")



total = 0
position: int = 50
zero_count: int = 0
seen = {'a'}
for line in lst:
	line.strip()
	low = line.split("-")[0]
	high = line.split("-")[1]
	for i in range(int(low), int(high)): 
		s = str(i)
		for j in range(1, len(s)): 
			if (len(s)%j == 0): 
				buf = s[0:(j)]
				if (s==buf* (len(s)//j) and (s not in seen)):
					total+=int(s)
					seen.add(s)
					print("--------")
					print(s)
					print("--------")

print(total)
