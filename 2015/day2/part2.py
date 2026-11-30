with open("2015/day2/doc.txt", "r") as file:
    lines = file.readlines()
res = 0
dim = []

for l in lines:
    splitted_line = l[:-1].split("x")
    new_line = []
    for i in range(len(splitted_line)):
        new_line.append(int(splitted_line[i]))
    dim.append(new_line)

for i in range(len(dim)):
    dim[i].sort()
    res += dim[i][0] * 2 + dim[i][1] * 2 + dim[i][0] * dim[i][1] * dim[i][2]
    print(dim[i], dim[i][0] * 2 + dim[i][1] * 2 + dim[i][0] * dim[i][1] * dim[i][2])
        
print(res)