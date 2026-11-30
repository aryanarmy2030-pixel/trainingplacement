student dict ={
    "roll_no": 1,
    "name": "Alice",
    "age": 20
}
print(student_dict["name"])  
roll_no = student_dict.get("roll_no")
print(roll_no)  

roll_no = student_dict.get("roll_no", "Not Found")
print(roll_no)
roll_no = student_dict.get("roll_no", "Not Found")
