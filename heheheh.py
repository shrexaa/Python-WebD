def outer():
    n=1
    def inner():
        nonlocal n
        n = n*3
    inner()
    inner()
    return n
print(outer()) #op = 9

a=5
def f():
    a=10
    print(a)
f()
print #op =10 & 5