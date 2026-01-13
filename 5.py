path = r"/Users/p/Desktop/dev/adventOfCode2025/input5.txt"
s = ""

lst = []
with open(path) as fd: 
	s = fd.read(); 
	lst = s.split("\n\n")  


intervals = []
for i in lst[0].split("\n"): 
	mid = i.find("-") 
	intervals.append((int(i[:mid]), int(i[mid+1:])))	
	
items = lst[1].split("\n")



if "" in items: 
	items.remove("")

lowInd = 0 
total = 0 

intervals.sort() 
print(intervals)


checked = -1 
for i in intervals: 
	low = i[0]
	high = i[1]

	print(total, low, high, checked,  max(checked, high+1) - max(checked, low))
	
	total += max(checked, high+1) - max(checked, low)
	checked = max(checked, high+1)


	
"""
for i in items: 
	for ind in range(len(intervals)):  
		if (int(intervals[ind][0]) <= int(i) <= int(intervals[ind][1])): 
			total+=1 
			print(i, intervals[ind])

			break




sort list 





"""
	


print(total)





