# print("Hello, world")

var = 10
print(type(var))

var = "Hello, world"
print(type(var))

# bool -> True, False
# float
# int
# str

# string comment

# multiply string comment

"""
comment1
fff
fff
fff
"""

# + - / * %

print(2**4)
print(7//2)

if True:
    pass
elif False:
    pass
else: pass

a = "True" if 5 < 10 else "False"
print(a)

# У Python тип даних прив'язується не до змінної а до значення яке ця змінна зберігає. Це і є динамічна типізація. В будь-який момент, у змінній можна зписати
# значення іншого типу данних, і це не буде помилкою.
# У Python всі значення створюються в heap. Єдине виключення, локальні змінні, які створююиься у функціях, локальні значення вони створюються в стек.

##### Cycles ######

while True:
    # cycle body
    print("While")
    if True:
        # if body
        pass
    break

for i in range(2):
    print("Range")


##### Exception #####
try:
    raise Exception("Unexptected situation")
except Exception as e:
    print(e)
finally:
    print("Спрацьовує в будь-якому випадку. Сталась помилка чи ні. Це повідомлення ми побачимо. Або інструкціїї які тут прописані виконаються")
    
###### Functions ######

def sample():
    print("Call sample() function")
    
sample()
print(sample)
print(sample.__name__)

# PascalCase
"""
public User CreateUser(UserDataModel UserData)

"""

# camelCase
"""
void createArray(int& size){}

js:
function makeSmth(){}

"""

# snake_case

def sample_with_parameters(param1, param2):
    print("Param1: ", param1)
    print("Param2: ", param2)

sample_with_parameters(1,2)

def sample_with_type_parameters(param1:int="", param2:str="")->bool:
    print("Param1: ", param1)
    print("Param2: ", param2)
    return False

# Дефолтні значення - якщо ви вже вказали дефолтне значення параметру, то усі слідуючі після нього параметри також мають мати дефолтне значення
# Python підтримує іменованні параметри, що це значить? Ви можете передавати аргументи у функцію без імені, або за іменем, не слідуючи заданому порядку.
# Якщо ви вже вказали аргумент за іменем, то усі послідуючі апргументи мають також передаватись вже за іменем.
sample_with_type_parameters(param2="Hello",param1=12)

# Усі змінні в Python немутабельні. Вони не змінюються

# var - це посилання(покажчик) на значення один. 
var = 1

# тут ми не змінюємо число 1. Тут перезаписується адреса, і вже var буде вказувати на число 3. При цьому 1 ніяк не змінилася
var += 2