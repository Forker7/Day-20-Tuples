def palind(r):
    e = len(r) - 1
    s = 0

    while (s<e):
        if (r[s] != r[e]):
            return False
        e -=1
        s += 1
    return True

r = (6,7,6,7)

if (palind(r)):
    print("TRUE")

else:
    print("False")