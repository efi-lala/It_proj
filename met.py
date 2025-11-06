def meter_to_feet(meters):
	feet = meter*3.28084
	print(meter, "meters is equal to", feet, "feet")

print("WElCOME to meter to feet convnter")
    
meter = float(input("Enter length in meter:"))

if meter<0:
	print("length can't be negative.Pls enter a positive number.")
elif meter==0:
    print("0 meter is always 0 feet")
elif meter>0:
	meter_to_feet(meter)


	