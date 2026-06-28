students_marks=[]
print("========Add Marks=======")
num=int(input("Enter the number of students:"))
x=1

while x<=num:
     m1=int(input("Enter the marks of first subject:"))
     m2=int(input("Enter the marks of second subject:"))
     m3=int(input("Enter the marks of third subject:"))
     m4=int(input("Enter the marks of fourth subject:"))
     m5=int(input("Enter the marks of fifth subject:"))
     
     total=m1+m2+m3+m4+m5
     students_marks.append(total)
     x+=1

 
 
for total in students_marks:
    per= (total/500)*100
    grade=""
    if per>=90 and per<=100:
        grade="A+"
    elif per>=80 and per<=90:
        grade+"A"
    elif per>=70 and per<=80:
        grade="B+"    
    elif per>=60 and per<=70:
        grade="B"    
    elif per>=50 and per<=60:
        grade="C"
    elif per>=40 and per<=50:
        grade="C+"
    else: 
        grade="NG"  

    
    print(total)
    print("Total percentage",per)
    print(grade)