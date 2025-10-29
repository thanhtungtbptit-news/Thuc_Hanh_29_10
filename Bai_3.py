student= {
    "p1":{ 'Name':'John', 'Age':25, 'Courses':[ 'CompSci']},   
    "p2":{ "Peter":"Peter", "Age":20 ,"Courses":["Math","Art"]}
}
student.get("name")
student["Major"]="Math"
student["City"]="Los Angeles"

print(student.keys())
print(student.values())
print(student.items())
print(f"Student p1 Name: {student['p1']['Name']}")
print(f"Student p2 Courses: {student['p2']['Courses']}")

