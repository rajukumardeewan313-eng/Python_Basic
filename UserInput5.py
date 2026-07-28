from datetime import datetime
age = int(input("Enter Your age = "))
current_year= datetime.now().year
year_100= current_year+(100-age)
print("You will turm 100 year old in" , year_100)