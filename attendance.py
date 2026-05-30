import pandas as pd

df = pd.read_csv("attendance_dataset_students.csv")

# Convert Data to List
students = df.to_dict(orient='records')


def quick_sort(data):

 
    if len(data) <= 1:
        return data

    # Pivot
    pivot = data[len(data) // 2]["attendance_percentage"]

  
    left = [x for x in data if x["attendance_percentage"] > pivot]

    middle = [x for x in data if x["attendance_percentage"] == pivot]

    right = [x for x in data if x["attendance_percentage"] < pivot]

    # Recursive 
    return quick_sort(left) + middle + quick_sort(right)


sorted_students = quick_sort(students)

print("ATTENDANCE MONITORING SYSTEM")
print("Sorted by Attendance Percentage")
print("-" * 50)

for student in sorted_students:

    print(f"Student ID : {student['student_id']}")
    print(f"Name       : {student['name']}")
    print(f"Course     : {student['course']}")
    print(f"Attendance : {student['attendance_percentage']}%")
    print("-" * 50)