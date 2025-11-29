# Q1. Mini Utility Project: Create a command-line utility to calculate student grades using dictionaries and loops.



demo_data = {
 'Rishikesh': {'score': 90.0, 'grade': 'A'}, 
 'Tulsi': {'score': 80.0, 'grade': 'B'}, 
 'Akash': {'score': 70.0, 'grade': 'C'}, 
 'Sk Moffasil': {'score': 60.0, 'grade': 'D'}, 
 'Tapajoy': {'score': 50.0, 'grade': 'Fail'}
 }


# Student Grade Calculator - Command Line Utility

def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "Fail"
    
def main():
    students = {}

    print('-'*50)
    print(f'Student Grade Calculator') 
    print('-'*50)

# Taking Student's Number Input From User:
    while True:
        try:
            studentNum = int(input("Enter The Number Of Student: "))
            if studentNum > 0:
                break
        except ValueError:
            print("Invalid Input! Please Enter The Number.")

    for i in range(studentNum):
        print(f'\n----Student {i+1}----')
        studentName: str = input(f"Enter The Student Name: ").strip()

        while True:
            try:
                score: float = float(input(f"Enter {studentName} Score: "))
                if 0 <= score <= 100:
                    break
                print("Score must be between 0 and 100.")
            except ValueError:
                print("Invalid Score! Please Enter The Valid Score.")

        students[studentName] = {
            'score' : score,
            'grade' : calculate_grade(score)
        }
# Display Result:

    print('\n' + "-"*50)
    print("STUDENT GRADE REPORT CARD")
    print('-'*50)

    print(f'{"Student name":<20} {"Score":<10} {"Grade":<10}')
    print('-'*50)


    for stdName, data in students.items():
        print(f'{stdName:<20} {data['score']:<10.2f} {data['grade']:<10}')

    total_score =  sum(data['score'] for data in students.values())
    avg_score = total_score / len(students)

    print('-'*50)
    print(f"Average Score: {avg_score:.2f}")
    print(f'Highest Score: {max(data['score'] for data in students.values()):.2f}')
    print(f'Lowest Score: {min(data['score'] for data in students.values()):.2f}')
    print('-'*50,'\n')

    print(f'Here Is Our Student List In Dictionary Formate:\n\n{students}')

if __name__ == '__main__':
    main()
