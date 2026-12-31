import csv
import json 

# with open("students.csv", "a", newline="") as file:
#     result = csv.reader(file)
#     add = csv.writer(file)


#     # for rows in result:
#     #     print(rows)

#     add.writerow(["awais khan", 45, "sartaj khan"])


with open("students.json", "r+") as file:
    data = json.load(file)

    data.append({
        "name" : "waqar khan",
        "father name": "SArtaj khan"})

    json.dump(data,file)