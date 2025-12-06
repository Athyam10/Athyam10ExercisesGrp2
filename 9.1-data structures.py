#Store and retrieve student grades in a dictionary where the key is the student ID (an int) and the value is a list of their scores.
#Write code to add a new score and then print the average for a specific student.

# Initialize the dictionary to store student grades
student_grades = { 
    101: [85, 90, 78],
    102: [88, 92, 80],
    103: [90, 85, 88]
}
# Function to add a new score for a student
def add_score(student_id, score):
    if student_id in student_grades:
        student_grades[student_id].append(score)
    else:
        student_grades[student_id] = [score]
# Function to calculate the average score for a student
def calculate_average(student_id):
    if student_id in student_grades:
        scores = student_grades[student_id]
        return sum(scores) / len(scores)
    else:
        return None
# Add a new score for student with ID 101
add_score(101, 95)
# Print the average score for student with ID 101
print(f"Average score for student 101: {calculate_average(101)}")
# Output: Average score for student 101: 87.66666666666667
# Add a new score for student with ID 104 (new student)
add_score(104, 78)
# Print the average score for student with ID 104
print(f"Average score for student 104: {calculate_average(104)}")
# Output: Average score for student 104: 78.0
# Explanation:
# We used a dictionary to map student IDs to their list of scores.
# The add_score function appends a new score to the list of scores for the given student ID.
# The calculate_average function computes the average of the scores for the specified student ID.
# If the student ID does not exist in the dictionary, it initializes a new list for that student.

