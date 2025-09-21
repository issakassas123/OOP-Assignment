from datetime import date
from Classes import Person
from College import College

class Student(Person):
    total = 0
    def __init__(self, first, middle, last, dob: date, gender, id, mobile: str):
        super().__init__(first, middle, last, dob, gender, id, mobile)
        if(self.getAge() > 18):
            if self.gender == 'Male':
                x = "1"
            if self.gender == 'Female':
                x = "2"

            self.number = f"{x}2022{x.zfill(4)}"
        Student.total += 1
    
    def setCollege(self):
        if College.getCapacity() > Student.total:
            College.update()
        else:
            print('the college cannot accept a new student')
            
    def getInfo(self):
        return f'{self.firstName} {self.middleName} {self.lastName}\nID: {self.number}'
                
p = Student(
    'issa',
    'jalal',
    'kassas',
    date(1993,12,25),
    'Male',
    1,
    '384734'
)