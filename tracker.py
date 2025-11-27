import sys

if len(sys.argv) == 3:
    classes_held = int(sys.argv[1])
    classes_attended = int(sys.argv[2])
    print("User provided values:")
else:
    classes_held = 40         
    classes_attended = 32    
    print("No input provided — using default values:")


attendance_percentage = (classes_attended / classes_held) * 100

print("\n----- STUDENT ATTENDANCE TRACKER -----")
print("Classes Held:", classes_held)
print("Classes Attended:", classes_attended)
print("Attendance Percentage: {:.2f}%".format(attendance_percentage))
