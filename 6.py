path = r"/Users/p/Desktop/dev/adventOfCode2025/input6.txt"
s = ""

lst = []
with open(path) as fd: 
	s = fd.read(); 
	lst = s.split("\n")  

while '' in lst:
	lst.remove('')



src = []

for i in lst: 

	tmp = i.split(" ")
	while '' in tmp:
		tmp.remove('')
	src.append(tmp)


length = (len(src[len(src)-1]))


totals = []
for i in range(len(src[len(src)-1])): 
	if src[len(src)-1][i] == "*": 
		totals.append(1)
	elif src[len(src)-1][i] == "+": 
		totals.append(0) 

for i in range(len(src)-1): 
	for j in range(len(src[i])): 
		if src[len(src)-1][j] == "*": 
			totals[j] = totals[j] * int(src[i][j])
			print(int(src[i][j]), "*", [j]) 
		elif src[len(src)-1][j] == "+": 
			totals[j] = totals[j] + int(src[i][j])
			print(int(src[i][j]), "+", [j]) 
		
print(sum(totals))

