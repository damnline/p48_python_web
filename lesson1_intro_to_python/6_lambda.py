# лямбда-функція - анонімна функція, тобто функція без імені. Створюється за допомогою ключового слова lambda, на відмінну від інших мов програмування, пітонівська лямбда
# може виконувати тільки одну інструкцію

greeting = lambda: print("hello")
greeting()

greeting = lambda user: print(f"Hello, {user}")
greeting("Ivan")

# lambda params: expression

# Для чого вона потрібна. В основному для передачі у параметри, як callback

import random as rnd

l = [rnd.randrange(20) for i in range(10)]
print(l)

l.sort(key=lambda x:x%2==0)
print(l)

l2 = l.copy()
print(list(map(lambda x: x**2, l2)))
print(list(filter(lambda x: x>10, l)))