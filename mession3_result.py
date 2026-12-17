
def get_grade(mark):

    if mark>=80:
        return "A+"
    elif mark>=70:
        return "A"
    elif mark>=60:
        return "A-"
    elif mark>=50:
        return "B"
    elif mark>=40:
        return "C"
    elif mark>=33:
        return "D"
    else:
        return "F" 

students={}
passed=0
fail=0
grade_count={}
Total_Mark=0
student_no=int(input("Enter How many student?:"))

for i in range(student_no):

    name=input("Enter Student Name:")
   
    while True:

        try:
            mark=float(input("Enter Mark:"))
            if 0<=mark<=100:
                break
            print("Mark must be between 0 to 100")
        except ValueError:
            print("Mark must be positive")

    students[name]={"mark":mark, "grade":get_grade(mark)}

for name, info in students.items():
    print (f"Name:{name} mark:{info['mark']} Grade:{info['grade']}")

if students:
    sort_students=sorted(students.items(), key= lambda item:item[1]["mark"], reverse=True)

#print("\n----------After Sorted---------")
#for name, info in sort_students:
#    print (f"Name:{name} mark:{info['mark']} Grade:{info['grade']}")

Hight_Name,Hight_mark=sort_students[0]
Lowest_name, Lowest_mark=sort_students[-1]
#print(f"Hight Mark: Name:{Name}, Mark:{Hight_mark} ")

print("Hight Information:")
print(f"{Hight_Name}  {Hight_mark}")

print("Lowest Information:")
print(f"{Lowest_name}  {Lowest_mark}")


for info in students.values():

    grade = info['grade']
    Total_Mark=Total_Mark+info['mark']
    
    if grade=="F":
        fail=fail+1
    else:
        passed=passed+1

    grade_count[grade]=grade_count.get(grade,0)+1


print(f"Average Mark: {Total_Mark/student_no:.2f}")
print(f"Passed: {passed}, Fail: {fail}")


for grade, count in grade_count.items():
    print(f"Grade:{grade}  Count: {count}")
    

