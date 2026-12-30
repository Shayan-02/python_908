# voroodi ❌
# khorroji ❌

def sayHello1():
    print("salam1 chetori")

# voroodi ❌
# khorroji ✅

def sayHello2():
    return "salam2 chetori"

# voroodi ✅
# khorroji ❌

def sayHello3(name):
    print(f"salam3 {name} chetori")

# voroodi ✅
# khorroji ✅

def sayHello4(name):
    return f"salam4 {name} chetori"


sayHello1()
print(sayHello2())
sayHello3("ali")
print(sayHello4("reza"))