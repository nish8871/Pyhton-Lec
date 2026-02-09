class Herb:
    def display(self):
        print("herb animal")


class Carn:
      def display(self):
        print("herb and Carn animal")

class Omni:
      def display(self):
        print("herb , Carn and Omni animal")


class Bear(Omni,Carn,Herb):
    def p(self):
        print("me ho bhalu ")



b1=Bear()

b1.display()
b1.p()