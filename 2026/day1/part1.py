with open("2026/day1/doc.txt", "r") as file:
    lines = file.readlines()
for i in range(len(lines)):
    lines[i] = lines[i][:len(lines[i])-1]
apparitions = dict()
top3 = [0, 0, 0]

for i in lines:
    if i in apparitions.keys():
        apparitions[i] += 1
    else:
        apparitions[i] = 1

for i in range(3):
    for app in apparitions.keys():
        if top3[i] > 0:
            if apparitions[app] > apparitions[str(top3[i])]:
                top3[i] = int(app)
        else:
            top3[i] = int(app)
        
    apparitions.pop(str(top3[i]))
            
print(top3[0] * top3[1] * top3[2])