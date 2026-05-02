from NumerologyLifePathDetails import NumerologyLifePathDetails

name = input("Enter your name: ")
birthdate = input("Enter your birthdate (mm-dd-yyyy): ")

person = NumerologyLifePathDetails(name, birthdate)

print("\n--- Numerology Results ---")
print("Name:", person.Name)
print("Birthdate:", person.Birthdate)
print("Life Path:", person.LifePath)
print("Description:", person.LifePathDescription)
print("Birth Day:", person.BirthDay)
print("Attitude:", person.Attitude)
print("Soul:", person.Soul)
print("Personality:", person.Personality)
print("Power Name:", person.PowerName)
