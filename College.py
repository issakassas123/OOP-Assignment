class College:
    totalStudent = 0
    def __init__(self , name : str , capacity):
        self.shortcut = ''
        self.name = name
        self.capacity = capacity
        for n in name.split():
            self.shortcut += n[0].upper()
        
            
    def getCapacity(self):
        return self.capacity
    
    def update(self):
        if College.totalStudent < self.getCapacity():
            College.totalStudent += 1
        else:
            print("let him/her choose another college.")
    
    def getInfo(self):
        return f"College: {self.name} ({self.shortcut}) with ({self.update()} out {self.capacity})"