# zusammenhang winkelgeschwindigkeit und bahngescheindigkeit

winkel = 0
bahn = 0
from math import pi
def winkel(w, r):
    umfang = 2 * r * r * pi
    return(umfang / w)

print(winkel(w= int(input("w")), r= int(input("r"))))