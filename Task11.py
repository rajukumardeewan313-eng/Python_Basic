H=int(input("Enetr the height of the tank = "))
L=int(input("Enetr the length of the tank = "))
B=int(input("eneytr the breath of the tank = "))
h=int(input("Enetr the height of the glass = "))
r=int(input("Enetr the radius of the glass = "))
pi=float(input("Enetr the pi value = "))
volume_of_tank=H*L*B
glass_volume=pi*r*r*h
glass=volume_of_tank//glass_volume
print("glass = " , glass)