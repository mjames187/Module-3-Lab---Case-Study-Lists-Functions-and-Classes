#Madeline James
#M03_Lab.py
#Accepts user input for a type of vehicle.
#If "car" is entered, the user is given the opportunity to enter additional information about the vehicle as prompted.
#After all information has been entered, it is repeated back to the user in clean and understandable formatting.
#Variable list:
#Vehicle.type - Stores the type of vehicle, such as car, boat, plane, etc.
#Automobile.year - Stores the year the automobile was made.
#Automobile.make - Stores the make of the automobile.
#Automobile.model - Stores the model of the automobile.
#Automobile.doors - Stores the number of doors the automobile has.
#Automobile.roof - Stores the type of roof the automobile has.
#userVehicleType - Stores user input for the vehicle's type. Later used for initializing an instance of the Automobile class.
#Query variables - Take user input for the associated class variable in their names, and are used for initializing an instance of the Automobile class.
#The query variables for the doors and roof are initialized beforehand with invalid placeholder values for the sake of two loops that ensure the user inputs a valid response.

class Vehicle:
    type = "UNDEFINED"
    def __init__(self,type):
        self.type = type

class Automobile(Vehicle):
    year = 0
    make = "UNDEFINED"
    model = "UNDEFINED"
    doors = 0
    roof = "UNDEFINED"
    def __init__(self,type,year,make,model,doors,roof):
        self.type = type
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

typeQuery = input("Input type of vehicle. Answer in all lowercase. ")

doorsQuery = 0
roofQuery = "UNDEFINED"

if typeQuery == "car":
    yearQuery = input("What year was the car made in? ")
    makeQuery = input("What is the car's make? ")
    modelQuery = input("What is the car's model? ")
    while doorsQuery != "2" and doorsQuery != "4":
        doorsQuery = input("How many doors does the car have? (2 or 4?) ")
    while roofQuery != "solid" and roofQuery != "sun roof":
        roofQuery = input("What type of roof does the car have? (solid or sun roof?) ")
    userVehicle = Automobile(typeQuery,yearQuery,makeQuery,modelQuery,doorsQuery,roofQuery)
    print("Vehicle type:", userVehicle.type)
    print("Year:", userVehicle.year)
    print("Make:", userVehicle.make)
    print("Model:", userVehicle.model)
    print("Number of doors:", userVehicle.doors)
    print("Type of roof:", userVehicle.roof)
else:
    print("Unfortunately, this program is only designed to handle cars.")