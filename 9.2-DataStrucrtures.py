#Create two sets, one of required courses and one of completed courses. 
#Find the set of courses the student still needs to take (set difference) and the set of all unique courses taken or needed (set union).

# Initialize sets for required and completed courses
required_courses = {"Math101", "Eng202", "Hist303", "CS404"}
completed_courses = {"Math101", "Eng202"}

# Find courses still needed
courses_needed = required_courses - completed_courses

# Find all unique courses taken or needed
all_courses = required_courses | completed_courses

print(f"Courses still needed: {courses_needed}")
print(f"All unique courses: {all_courses}")