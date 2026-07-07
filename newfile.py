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
students= [
    student("Anas",101,78,45,66),
    student("ali",102,55,61,89),
    student("zeshaan",103,87,65,43),
    student("Fatima",104,92,88,95),
    student("Ahmed",105,76,82,70),
    student("Sara",106,88,91,85),
    student("Hassan",107,65,73,68),
    student("Layla",108,95,87,92),
    student("Omar",109,72,79,81),
    student("Noor",110,89,84,88),
    student("Karim",111,58,62,70),
    student("Leila",112,91,93,89),
    student("Bilal",113,67,75,72),
    student("Amina",114,87,85,90),
    student("Rashid",115,73,80,77),
    student("Dina",116,94,90,93),
    student("Samir",117,61,68,74),
    student("Hana",118,86,82,87),
    student("Tariq",119,79,81,80),
    student("Maya",120,90,89,91),
]
seat = int(input("enter your seat no. ="))
found = False
for s in students:
    if seat == s.seat_no:
        s.show_marksheet()
        found =True
        break
    else:
        print("invalid seat no.")
