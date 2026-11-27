class emp:
    salay=2000
    increment=20
    @property
    def salaryafterincrement(self):
        return (self.salay + (self.salay * (self.increment/100)))
    @salaryafterincrement.setter
    def salaryafterincrement(self, salay):
        self.increment=( (salay/self.salay) -1)*100
e=emp()
# print(e.salaryafterincrement)
e.salaryafterincrement=2400
print(e.increment)