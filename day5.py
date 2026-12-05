import re
from itertools import product

class Button:

    def __init__(self, values, btnType):
        self.values = values
        self.type = btnType

    def getValue(self):
        return self.values

    def getType(self):
        return self.type

    def __repr__(self):
        return f"Button({self.type!r}, {self.values!r})"

class Microwave:

    def __init__(self, btnMap):
        self.display = "0"
        self.buttons = set()
        for key, value in btnMap.items():
            for item in value:
                self.buttons.add(Button(item, key))

    def getButtons(self):
        return self.buttons

    def getDisplay(self):
        if not self.display.isdigit():
            raise ValueError(f"Issue with display value {self.display}")
        return int(self.display)

    def getDisplayStr(self):
        return self.display

    def setDisplay(self, num):
        self.display = str(num)

    def reset(self):
        self.display = "0"

    def useBtn(self, btn):
        display = self.getDisplay()
        btnValue = btn.getValue()
        btnType = btn.getType()
        if btnType == "append":
            self.useAppend(btnValue, display)
        elif btnType == "multiply":
            self.useMultiply(btnValue, display)
        elif btnType == "divide":
            self.useDivide(btnValue, display)
        elif btnType == "oct":
            self.useOctal(display)
        elif btnType == "bksp":
            self.useBksp(display)
        elif btnType == "replace":
            self.useReplace(self.display, btnValue)
        else:
            raise RuntimeError(f"Invalid Button {btn}")

    def useAppend(self, btnValues, display):
        btnValue = btnValues[0]
        self.setDisplay(display * 10 + btnValue) if not display == 0 else self.setDisplay(btnValue)

    def useMultiply(self, btnValues, display):
        btnValue = btnValues[0]
        if not display == 0: self.setDisplay(display * btnValue)

    def useDivide(self, btnValues, display):
        btnValue = btnValues[0]
        self.setDisplay(display // btnValue)

    def useOctal(self, display):
        oct_str = format(display, 'o')
        self.setDisplay(int(oct_str))

    def useBksp(self, display):
        self.setDisplay(display // 10)

    def useReplace(self, display, values):
        if len(values) < 2: raise ValueError("Invalid button value")
        display = display.replace(str(values[0]), str(values[1]))
        self.setDisplay(int(display))



def find_match(inp, numToFind=1, rgx=r"\d+"):
    matches = re.findall(rgx, inp)
    if not len(matches) == numToFind:
        raise ValueError(f"Invalid Input {inp}")
    return tuple([int(x) for x in matches])
    

def parseInput():
    buttons = {"divide" : set(), "multiply" : set(), "replace": set(), "append": set(), "bksp": set(), "oct": set()}
    with open("./inputs/day5/1.txt", "r") as f:
        inputs = f. readline().strip().split()
        for inp in inputs:
            if "/" in inp:
                buttons["divide"].add(find_match(inp))
            elif "*" in inp:
                buttons["multiply"].add(find_match(inp))
            elif "->" in inp:
                buttons["replace"].add(find_match(inp, 2))
            elif "bksp" in inp:
                buttons["bksp"].add(tuple([1]))
            elif "oct" in inp:
                buttons["oct"].add(tuple([1]))
            elif inp.strip("[]").isdigit():
                buttons["append"].add(find_match(inp))
            else:
                raise ValueError(f"Invalid Input {inp}")
        return buttons
    raise RuntimeError("Couldn't parse Input")

def sol():
    inp = parseInput()
    microwave = Microwave(inp)
    buttons = microwave.getButtons()

    reachable_numbers = set()
    for r in range(1, 4):
        for combo in product(buttons, repeat=r):
            for btn in combo:
                temp_display = microwave.getDisplay()
                if temp_display > 9999:
                    break
                microwave.useBtn(btn)
            curr_display = microwave.getDisplay()
            if curr_display < 10000:
                reachable_numbers.add(curr_display)
            microwave.reset()

    return sum(reachable_numbers) 

print(sol())
