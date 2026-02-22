m = float(input("Mass kg :"))
g = 9.81
V = float(input("Velocity m/s : "))
v = float(input("volume kg/m^3 :"))



D = m/v
W = m*g
Ek = (m*V*V)/2
print("Density :" , D , "kg/m^3")
print("kinetic energy :" , Ek , "J")
print("Weight :" , W , "N")