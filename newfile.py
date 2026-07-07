class student:
    def __init__(self, name, seat_no, maths, science, english):
        self.name = name
        self.seat_no = seat_no
        self.maths = maths
        self.science = science
        self.english  = english
    def show_marksheet(self):
        print("Name =",self.name)
        print("Seat no. =",self.seat_no)
        print("Maths =",self.maths)
        print("Science =",self.science)
        print("English =",self.english)
        total =self.maths + self.science + self.english
        per = total/3
        print("Total =",total)
        print("percentage =",per)
        if per >= 35 and self.english >= 35 and self.science >= 35:
            print ("congratulations🎉 you have passed the Exam")
        else:
            print("sorry better luck next time 👋🥲")
students= [student("Anas",101,78,45,66), student("ali",102,55,61,89), student("zeshaan",103,87,65,43),]
seat = int(input("enter your seat no. ="))
found = False
for s in students:
    if seat == s.seat_no:
        s.show_marksheet()
        found =True
        break
    else:
        print("invalid seat no.")