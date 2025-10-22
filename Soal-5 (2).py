a = int(input("Gol tim 1: "))
b = int(input("Gol tim 2: "))
c = int(input("Gol tim 3: "))
d = int(input("Gol tim 4: "))

maks = a
if b > maks: 
    maks = b
if c > maks:
    maks = c
if d > maks: 
    maks = d

minn = a
if b < minn: 
    minn = b
if c < minn: 
    minn = c
if d < minn: 
    minn = d

print("Gol terbanyak:", maks)
print("Gol tersedikit:", minn)