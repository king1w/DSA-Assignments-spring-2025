def calculate_grade(evaluation_table):
    while True:
        try:
            exam = int(input("How many exam points did you get (0-24)? "))
            demo = int(input("How many assignment points did you get (0-12)? "))
            if 0 <= exam <= 24 and 0 <= demo <= 12:
                total = exam + demo
                break  # Exit the loop if valid inputs are provided
            else:
                print("Points must be within the valid ranges (exam: 0-24, assignment: 0-12).")
        except ValueError:
            print("Invalid input! Please enter numeric values.")

    for grade, min_points in evaluation_table.items():
        if total >= min_points:
            print(f"With total points {total}, the final grade was {grade}")
            break

def main():
    evaluation_table = {5: 32, 4: 28, 3: 24, 2: 18, 1: 15, 0: 0}
    calculate_grade(evaluation_table)

main()
