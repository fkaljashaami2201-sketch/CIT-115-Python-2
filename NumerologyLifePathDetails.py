# Name: Fahad Aljashaami
# Assignment: Numerology Inheritance
# Reflection:
# I liked learning how to use inheritance because it let me build on my old class without changing it.
# It made the code easier to manage and reuse.
# I struggled with getting the files to connect and fixing import errors.
# It took some time to understand how Python looks for files in the same folder.
# Decoration (property) works by turning methods into attributes so you can access them like variables.
# It helps make the code cleaner and easier to read instead of calling a lot of getter functions.
# 1. I learned how to use inheritance to extend a class without modifying the original.
# 2. I learned how to use @property to make methods behave like attributes.


class Numerology:
    def __init__(self, name, birthdate):
        self.name = name
        self.birthdate = birthdate

    def reduce_number(self, num):
        while num > 9:
            total = 0
            for digit in str(num):
                total += int(digit)
            num = total
        return num

    def getName(self):
        return self.name

    def getBirthdate(self):
        return self.birthdate

    def getLifePath(self):
        total = 0
        for ch in self.birthdate:
            if ch.isdigit():
                total += int(ch)
        return self.reduce_number(total)

    def getBirthDay(self):
        digits = ""
        for ch in self.birthdate:
            if ch.isdigit():
                digits += ch
        day = digits[2:4]
        return self.reduce_number(int(day))

    def getAttitude(self):
        digits = ""
        for ch in self.birthdate:
            if ch.isdigit():
                digits += ch
        month = int(digits[0:2])
        day = int(digits[2:4])
        return self.reduce_number(month + day)

    def letter_value(self, ch):
        ch = ch.upper()
        if ch in "AJS": return 1
        elif ch in "BKT": return 2
        elif ch in "CLU": return 3
        elif ch in "DMV": return 4
        elif ch in "ENW": return 5
        elif ch in "FOX": return 6
        elif ch in "GPY": return 7
        elif ch in "HQZ": return 8
        elif ch in "IR": return 9
        return 0

    def getSoul(self):
        total = 0
        for ch in self.name:
            if ch.upper() in "AEIOU":
                total += self.letter_value(ch)
        return self.reduce_number(total)

    def getPersonality(self):
        total = 0
        for ch in self.name:
            if ch.isalpha() and ch.upper() not in "AEIOU":
                total += self.letter_value(ch)
        return self.reduce_number(total)

    def getPowerName(self):
        return self.reduce_number(self.getSoul() + self.getPersonality())


class NumerologyLifePathDetails(Numerology):

    def __init__(self, name, birthdate):
        super().__init__(name, birthdate)

    @property
    def Name(self):
        return self.getName()

    @property
    def Birthdate(self):
        return self.getBirthdate()

    @property
    def LifePath(self):
        return self.getLifePath()

    @property
    def BirthDay(self):
        return self.getBirthDay()

    @property
    def Attitude(self):
        return self.getAttitude()

    @property
    def Soul(self):
        return self.getSoul()

    @property
    def Personality(self):
        return self.getPersonality()

    @property
    def PowerName(self):
        return self.getPowerName()

    @property
    def LifePathDescription(self):
        lp = self.LifePath

        if lp == 1:
            return "The Independent: Wants to work and think for themselves"
        elif lp == 2:
            return "The Mediator: Wants peace and avoids conflict"
        elif lp == 3:
            return "The Performer: Creative and likes attention"
        elif lp == 4:
            return "The Teacher: Honest and hard working"
        elif lp == 5:
            return "The Adventurer: Likes travel and new experiences"
        elif lp == 6:
            return "The Caregiver: Responsible and cares about others"
        elif lp == 7:
            return "The Naturalist: Enjoys nature and thinking deeply"
        elif lp == 8:
            return "The Executive: Focused on success and money"
        elif lp == 9:
            return "The Humanitarian: Helps others and is compassionate"
        else:
            return "Unknown"



if __name__ == "__main__":
    name = input("Enter your name: ")
    birthdate = input("Enter your birthdate (mm-dd-yyyy): ")

    person = NumerologyLifePathDetails(name, birthdate)

    print("\n--- Numerology Results ---")
    print("Name:", person.Name)
    print("Birthdate:", person.Birthdate)
    print("Life Path:", person.LifePath)
    print("Description:", person.LifePathDescription)
