#Program to store student attendance records and calcualte attendance percentage.
print("Attendance")
attendance=[]
while True:
	name=input("Enter the name:")
	date=input("Enter the date:")
	p_a=input("P/A:")
	attendance.append([name,date,p_a])
	if input("Repeat?(yes/no):")!="yes":
		break
print(attendance)
student = input("Enter the student name: ")
present_days = 0
total_days = len(attendance)  # count from data

for record in attendance:
    if record[0] == student and record[2].upper() == "P":
        present_days += 1

percentage = (present_days / total_days) * 100

print("Present days:", present_days)
print("Attendance %:", percentage)
