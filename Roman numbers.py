class Roman_Numbers():
    def __init__(self, number):
        self.number = number
        self.roman = {1 : "|",
                      2 : "||",
                      3 : "|||",
                      4 : "|V",
                      5 : "V",
                      6 : "V|",
                      7 : "V||",
                      8 : "V|||",
                      9 : "|X",
                      10 : "X"}
    
    def check(self):
        for num in self.roman:
            if num == self.number:
                print(self.roman[num])

try:
    x = int(input("Enter a digit from 1 - 10:- "))
    if x > 10 or x < 1:
        print("Number out of range.")

    z = Roman_Numbers(x)
    z.check()
except ValueError:
    print("You have entered a string please enter a digit from 1 - 10.")