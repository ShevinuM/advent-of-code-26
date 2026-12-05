import sys

sys.setrecursionlimit(20000)


inp1 = [["A", 9], ["M", 9], ["D", 2], ["R", [1, 9]], ["O"], ["B"]]

inp2 = [
    ["D", 3],
    ["M", 9],
    ["R", [1, 9]],
    ["M", 6],
    ["B"],
    ["O"],
    ["A", 3],
    ["R", [0, 9]],
    ["A", 6],
]

buttons = inp2


def press(button, display):
    if button[0] == "A":
        return (display * 10 + button[1]) if not display == 0 else button[1]
    elif button[0] == "M":
        return (display * button[1]) if not display == 0 else display
    elif button[0] == "D":
        return display // button[1]
    elif button[0] == "O":
        oct_str = format(display, "o")
        return int(oct_str)
    elif button[0] == "B":
        return display // 10
    elif button[0] == "R":
        return int(str(display).replace(str(button[1][0]), str(button[1][1])))
    else:
        raise ValueError(f"Invalid Inputs {button} {display}")


def dfs(button, display, nums):
    new_display = press(button, display) if button is not None else display
    if new_display > 9999 or new_display < 0 or new_display in nums:
        return nums
    nums.add(new_display)
    for new_button in buttons:
        dfs(new_button, new_display, nums)
    return nums


res = dfs(None, 0, set())
print(sum(res))
