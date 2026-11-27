class TwoD_vector:
    def __init__(self, i, j):
        self.i=i
        self.j=j
    def show(self):
        print(f"The vectors are {self.i}i + {self.j}j")

class ThreeD_vector(TwoD_vector):
    def __init__(self, i, j, k):
        super().__init__(i, j)
        self.k=k
    def show(self):
        print(f"The vectors are {self.i}i + {self.j}j + {self.k}k")

a=ThreeD_vector(7, 9, 76)
a.show()