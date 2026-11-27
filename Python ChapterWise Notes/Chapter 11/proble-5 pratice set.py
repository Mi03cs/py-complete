class vector:
    def __init__(self, i, j, k):
        self.i=i
        self.j=j
        self.k=k
        
    def __add__(self, other):
        return vector(self.i+other.i, self.j+other.j, self.k+other.k)
    
    def __mul__(self, other):
        return vector(self.i*other.i, self.j*other.j, self.k*other.k)
    
    def __str__(self):
        return f"{self.i} + {self.j} + {self.j}"
    
v1=vector(1,2,3)
v2=vector(4,5,6)
v3=vector(7,8,9)
print(v1+v2)
print(v1*v2)
