path = r"/Users/p/Desktop/dev/adventOfCode2025/input4.txt"
s = ""

lst = []
with open(path) as fd: 
	s = fd.read(); 
	lst = s.split("\n")  

if "" in lst: 
	lst.remove("")


total = 0


def checkNearest(lst, row, col): 
	tot = 0 
	for i in range( row-1, row+2, 1): 
		for j in range( col-1, col+2, 1):
			if (i!=-1 and j!=-1 and i<len(lst[0]) and j<len(lst) ):
				if (lst[j][i]=="@" or lst[j][i]=="x"):
					tot+=1
	return tot 


def findtotal(lst): 
	total = 0 
	seen = []
	for row in range(len(lst)):
		for col in range(len(lst[row])): 
			if lst[col][row] == "@": 
				if (checkNearest(lst, row, col)) < 5: 
					total+=1 
					seen.append((row, col))

	
	newlst = []
	for i in range(len(lst)):
		s = ""
		for j in range(len(lst[i])): 
			if (j, i) in seen: 
				s+= "."
			else: 
				s+= lst[i][j]
		newlst.append(s)
	return total, newlst


print(lst)
x, y = findtotal(lst)


last = -1
total = 0 

while last!=total: 
	
	last = total 
	i, lst = findtotal(lst)
	total += i



print(total)