from NumerologyLifePathDetails import NumerologyLifePathDetails


name = input("Enter your name: ")
while name.strip() == "":
    print("Name cannot be empty.")
    name = input("Enter your name: ")


birthdate = input("Enter your birthdate (mm-dd-yyyy): ")

while len(birthdate) != 10 or (birthdate[2] not in "-/" or birthdate[5] not in "-/"):
    print("Invalid birthdate format.")
    birthdate = input("Enter your birthdate (mm-dd-yyyy): ")


person = NumerologyLifePathDetails(name, birthdate)


print("\n--- Numerology Results ---")
print("Name:", person.Name)
print("Birthdate:", person.Birthdate)
print("Life Path:", person.LifePath)
print("Life Path Description:", person.LifePathDescription)
print("Birth Day:", person.BirthDay)
print("Attitude:", person.Attitude)
print("Soul:", person.Soul)
print("Personality:", person.Personality)
print("Power Name:", person.PowerName)
