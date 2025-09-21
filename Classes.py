from datetime import date

class Person:
    def __init__(self, first, middle, last, dob: date, gender, id, mobile : str):
        self.firstName = first
        self.middleName = middle
        self.lastName = last
        self.dob = dob
        self.gender = gender
        self.__id = id
        splitList = mobile.split('-')
        if len(splitList) == 3:
            if len(splitList[0]) == 3 and len(splitList[1]) == 3 and len(splitList[2]) == 4:
                    self.mobile = mobile
            else:
                print('There is an error')
        else:
            print('There is an error')
    
    def getId(self):
        return self.__id
    
    def getAge(self):
        today = date.today()
        age = today.year - self.dob.year
        return age

class College:
    def __init__(self , name : str , capacity):
        self.name = name
        self.capacity = capacity
        self.shortcut = ''
        for n in name.split():
            self.shortcut += n[0].upper()
        self.totalStudent = 0
    
    def getName(self):
        return self.name
    
    def getShortcut(self):
        return self.shortcut
    
    def getCapacity(self):
        return self.capacity
    
    def updateTotalStudents(self):
        if self.totalStudent <= self.capacity:
            self.totalStudent += 1
        else:
            print("let him/her choose another college.")
    
    def getInfo(self):
        return f"College: {self.name} ({self.shortcut}) with ({self.totalStudent} out {self.capacity})"

class Student(Person):
    total = 0 ; registration = 0
    def __init__(self, first, middle, last, dob: date, gender, id, mobile: str):
        super().__init__(first, middle, last, dob, gender, id, mobile)
        if(self.getAge() > 18):
            if self.gender == 'Male':
                x = "1"
            if self.gender == 'Female':
                x = "2"
            Student.registration += 1
            self.number = f"{x}2022{str(Student.registration).zfill(4)}"
    
    def totalStudent(self):
        return self.total
    
    def setCollege(self , college : College):
        self.total += 1
        if college.getCapacity() >= self.total:
            college.updateTotalStudents()
            print(f'Student registered successfully in {college.getName()} {college.getShortcut()}')
        else:
            print('the college cannot accept a new student')
            
    def getInfo(self):
        return f'{self.firstName} {self.middleName} {self.lastName}\nID: {self.number}'

college1 = College(
    'Information technology',
    3
)

college2 = College(
    'Computer Science',
    2
)

student1 = Student(
    'issa',
    'jalal',
    'kassas',
    date(1993 , 12 , 25),
    'Male',
    3235,
    '961-705-7300'
)

student2 = Student(
    'shima',
    'nasser',
    'fouad',
    date(2000 , 8 , 12),
    'Female',
    5424,
    '927-321-5416'
)

student3 = Student(
    'ahmad',
    'omar',
    'hussein',
    date(1995 , 10 , 3),
    'Male',
    5246,
    '961-705-7300'
)

student1.setCollege(college1)
student2.setCollege(college1)
student3.setCollege(college2)

print(college1.getInfo())

print(student1.getInfo())
print(student2.getInfo())