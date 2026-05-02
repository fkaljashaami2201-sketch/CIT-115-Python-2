# Name: Fahad Aljashaami
# Assignment: Numerology Classes
# Reflection: I liked learning how to make a class and use functions together.
#I struggled with indentation and getting the class to run correctly.
# A previous assignment could be rewritten by putting the code into a class
#and using methods to organize the work better.
#Share exactly 2 things you learned on this assignment:
#1. I learned how to use __init__ and self in a class.
#2. I learned how to break problems into methods and reuse code.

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

        if ch in "AJS":
            return 1
        elif ch in "BKT":
            return 2
        elif ch in "CLU":
            return 3
        elif ch in "DMV":
            return 4
        elif ch in "ENW":
            return 5
        elif ch in "FOX":
            return 6
        elif ch in "GPY":
            return 7
        elif ch in "HQZ":
            return 8
        elif ch in "IR":
            return 9
        else:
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

    def __str__(self):
        return (
            "Name: " + self.getName() + "\n" +
            "Birthdate: " + self.getBirthdate() + "\n" +
            "Life Path Number: " + str(self.getLifePath()) + "\n" +
            "Birth Day Number: " + str(self.getBirthDay()) + "\n" +
            "Attitude Number: " + str(self.getAttitude()) + "\n" +
            "Soul Number: " + str(self.getSoul()) + "\n" +
            "Personality Number: " + str(self.getPersonality()) + "\n" +
            "Power Name Number: " + str(self.getPowerName())
        )


name = input("Enter your name: ")
birthdate = input("Enter your birthdate (MMDDYYYY): ")

person = Numerology(name, birthdate)

print("\n--- Numerology Results ---")
print(person)
