# Name: Fahad Aljashaami
# Assignment: Numerology Inheritance
# Reflection:
# I liked learning how inheritance works because I could reuse my old class
# without changing the original code. It made the program easier to organize.
# I struggled a little with understanding properties and decorators at first.
# After practicing more, I understood how they make code cleaner to use.
# Decorators like @property let methods act like variables instead of calling
# getter functions all the time. This helps keep code simple and readable.
# 1. I learned how inheritance can extend another class.
# 2. I learned how to use @property decorators in Python.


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

        descriptions = {
            1: "The Independent: Wants to work and think for themselves",
            2: "The Mediator: Wants peace and avoids conflict",
            3: "The Performer: Creative and likes attention",
            4: "The Teacher: Honest and hard working",
            5: "The Adventurer: Likes travel and new experiences",
            6: "The Caregiver: Responsible and cares about others",
            7: "The Naturalist: Enjoys nature and thinking deeply",
            8: "The Executive: Focused on success and money",
            9: "The Humanitarian: Helps others and is compassionate"
        }

        return descriptions.get(self.LifePath, "Unknown")
