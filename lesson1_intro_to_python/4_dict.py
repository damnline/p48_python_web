# словник - колекція пар(ключ=значення) де ключі мають бути унікальними

d = {}
d= {
    "item1":"value",
    "item2":[1,2,3,4,5],
    "item3":{
        "item1":{

        }
    }
}
d = dict()

print(len(d))

d["item1"] = "Hello"
print(d['item1'])

'''
dict
    .values() -> повертає значення
    .keys() -> повертаються тільки ключі
    .items() -> повертає набір кортежів по два елементи(ключ, значення)
'''

print(d.items())

for k,v in d.items():
    print(f"[{k}] = \"{v}\"")
    
d.update(name='Ivan', age=17)

print(d)

# !KeyError -> not found key '2'
# d[2] 

print(d.get(2, 'NotFound'))

print(d.pop('name'))

print(d)

print(d.popitem())
print(d)