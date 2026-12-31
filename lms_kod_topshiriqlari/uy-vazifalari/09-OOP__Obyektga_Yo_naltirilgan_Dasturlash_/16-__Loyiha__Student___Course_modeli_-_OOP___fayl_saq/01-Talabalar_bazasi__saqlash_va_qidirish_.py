import sys
class Student:
    def __init__(self, name, grade): self.name, self.grade = name, grade
class Database:
    def __init__(self): self.records={}
    def save(self, student): self.records[student.name]=student
    def load(self, name): return self.records.get(name)
db=Database()
for line in sys.stdin.read().splitlines():
    line=line.strip()
    if line=='STOP': break
    p=line.split()
    if p[0]=='add': db.save(Student(p[1],int(p[2])))
    else:
        s=db.load(p[1]); print(s.grade if s else 'Topilmadi')
