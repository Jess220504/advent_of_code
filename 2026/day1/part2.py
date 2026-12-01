with open("2026/day1/doc.txt", "r") as file:
    lines = file.readlines()
for i in range(len(lines)):
    lines[i] = lines[i][:len(lines[i])-1]
apparitions = dict()
bottom3 = [0, 0, 0]

for i in lines:
    if i in apparitions.keys():
        apparitions[i] += 1
    else:
        apparitions[i] = 1

for i in range(3):
    for app in apparitions.keys():
        if bottom3[i] > 0:
            if apparitions[app] < apparitions[str(bottom3[i])]:
                bottom3[i] = int(app)
        else:
            bottom3[i] = int(app)
        
    apparitions.pop(str(bottom3[i]))
            
print(bottom3[0] * bottom3[1] * bottom3[2])