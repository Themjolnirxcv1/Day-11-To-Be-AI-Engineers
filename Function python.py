# 1️⃣ Python Functions 
# Fungsi = mesin kecil biar ga nulis ulang kode yang sama

def greet(name):
    # fungsi ini nerima parameter name
    print("Hello", name)

greet("Riq")      # manggil fungsi
greet("Gap")

# Function + return

def add(a, b):
    return a + b  # balikkan nilai

result = add(3, 5)
print(result)


# 📌 Intinya
#     def bikin fungsi
#     return ngirim hasil
#     Tanpa return → hasilnya None


# -------------------------------------------------------------------------------------------------------------------------------------------


# 2️⃣ Function Arguments (Biar fleksibel)
# Default value

def say_hi(name="friend"):
    print("Hi", name)

say_hi()
say_hi("Riq")

# Keyword vs Positional

def intro(name, age):
    print(name, age)

intro("Riq", 18)          # positional
intro(age=18, name="Riq") # keyword



# -------------------------------------------------------------------------------------------------------------------------------------------




# 3️⃣ *args dan **kwargs (Biar bisa terima banyak input)
# *args → banyak positional
def total(*numbers):
    # numbers jadi tuple
    return sum(numbers)

print(total(1, 2, 3, 4))

# **kwargs → banyak keyword
def profile(**data):
    # data jadi dictionary
    for key, value in data.items():
        print(key, "=", value)

profile(name="Riq", age=18, city="Bekasi")


# 📌 Pola otak
#     *args = bebas jumlah, bentuk tuple
#     **kwargs = bebas jumlah, bentuk dict


# -------------------------------------------------------------------------------------------------------------------------------------------




# 4️⃣ Scope 
x = 10  # global

def test():
    x = 5   # local
    print(x)

test()
print(x)

# global keyword
x = 10

def change():
    global x
    x = 20

change()
print(x)


# 📌 LEGB rule: Local → Enclosing → Global → Built-in


# -------------------------------------------------------------------------------------------------------------------------------------------




# 5️⃣ Decorators 

# Decorator = fungsi nambahin kemampuan ke fungsi lain.

def uppercase(func):
    def wrapper():
        return func().upper()
    return wrapper

@uppercase
def say_hello():
    return "hello riq"

print(say_hello())

# Aman pakai *args **kwargs
def logger(func):
    def wrapper(*args, **kwargs):
        print("Function called")
        return func(*args, **kwargs)
    return wrapper


# 📌 Mindset:
#     Decorator = function pembungkus, bukan sihir


# -------------------------------------------------------------------------------------------------------------------------------------------




# 6️⃣ Lambda 
add = lambda a, b: a + b
print(add(3, 4))


# Dipakai barengan:

numbers = [1, 2, 3, 4]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)


# 📌 Jangan ribet pake lambda, buat yang pendek & jelas


# -------------------------------------------------------------------------------------------------------------------------------------------



# 7️⃣ Recursion 
def factorial(n):
    if n == 1:
        return 1      # base case
    return n * factorial(n - 1)

print(factorial(5))


# 📌 Wajib ada base case
    # Kalau engga → Python ngamuk (stack overflow)



# -------------------------------------------------------------------------------------------------------------------------------------------



# 8️⃣ Generators (Hemat RAM dengan yield)
def count_up(n):
    i = 1
    while i <= n:
        yield i
        i += 1

for x in count_up(5):
    print(x)

# Generator expression
gen = (x*x for x in range(5))
print(list(gen))


# 📌 yield = pause, bukan stop
# 📌 Cocok buat data gede