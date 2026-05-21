list_of_list=[[1,2,3],[4,5,6,7],[8,9]]
for items in list_of_list:
    for item in items:
        print(items)

numbers=[273, 103, 5 ,32 ,65, 9, 72, 800, 99]
for number in numbers:
    if len(str(number))==1:
        print(number,"는 1자릿수입니다.")
    if len(str(number))==2:
        print(number, "는 2자릿수입니다.")
    if len(str(number))==3:
        print(number, "는 3자릿수입니다.")


numbers=[1,2,3,4,5,6,7,8,9]
output=[[],[],[]]

for number in numbers:
    output[(number+2)%3].append(number)

print(output)
j=0
for i in range(0,len(numbers)//2):
    j=i*2+1
    print(f"i={i}, j={j}")
    numbers[j]=numbers[j]**2
print(numbers)

# dict={}
# print("요소 추가 이전:", dict)
# dict ["name"]='sam'
# print( dict["name"])
# dict["age"]=20
# print(dict)

pets=[
      {"name":'구름', "age": 5}, 
      {"name":'초코', "age": 3},
      {"name":'아지', "age": 1},
      {"name":'랑이', "age": 1}
      ]
print(pets)
print("#우리동네애완동물들")
a=0
for a in pets:
    print(f"{a['name']} {a['age']}살")

numbers=[1,3,4,2,3,3,1,2,2,4,5,6,6,7,6,5,3,2,2,5,7,9,0,9,7,6]
counter={}
for number in numbers:
    if number in counter:
        counter[number]=counter[number]+1
    elif number not in counter:
        counter[number]=1

print(counter)

character = {
    "name": "기사",
    "level":12,
    "items":{
        "sword":"불꽃의 검",
        "armor":"풀플레이트"
    },
    "skill":["베기", "세게 베기", "아주 세게 베기"]
}

for key in character:
    if type(character[key]) is dict:
        for small_key in character[key]:
            print(small_key, ":", character[key][small_key])
    elif type(character[key]) is list:
        for item in character[key]:
            print(key, ":", item)
    else:
        print(key, ":", character[key])

print(type(character["items"]))













#     print(f"{key} : {character[key]}")
#     if type(character[key])==dict:
#         for b in key:
#             print(f"{b} : {items[b]}")

    
# print(type(key))