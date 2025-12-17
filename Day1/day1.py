with open("Day1/input.txt", "r") as file:
    content = file.read()  # Read file into a string
    lines = content.splitlines() #list with newlines removed


class Dial:
    def __init__(self, current_number=50, password_count=0):
        self.current_number = current_number
        self.password_count = password_count
        self.lands_on_zero = 0

    def rotate(self, line):
        if line[0] == "R":
            self.current_number += int(line[1:])
             
        else:
            if self.current_number == 0:
                # update password count
                self.password_count -= 1
                # print("password counted down")
            self.current_number -= int(line[1:])
             
    
    def reset(self):
        while self.current_number < 0:
            self.current_number += 100
            self.password_count += 1
            # print("left rotation password count up")
            if self.current_number == 0:
                break
        while self.current_number > 99:
            self.current_number -= 100
            if self.current_number == 0:
                break
            self.password_count += 1
            # print("right rotation password count up")
        if self.current_number == 0:
            self.password_count += 1
            self.lands_on_zero += 1
            # print("Landed on 0")

        
        # print(self.password_count)



dial = Dial()
for line in lines:
    dial.rotate(line)
    dial.reset()
print(f"Part 1 Solution: {dial.lands_on_zero}")
print(f"Part 2 Solution: {dial.password_count}")
