# Import the exam_builder module so we can use its helper functions
import exam_builder
# Ask the user for their name and return it
def get_name():
    return input("Please Enter Your Name: ")
# Print a personalized greeting message for the professor
def greet_professor(name):
    print("Hello Professor. " + name + ", I am here to help you create exams from a question bank.")
# Keep asking a yes/no question until the user enters a valid yes or no answer
def ask_yes_no(question):
    while True:
# Clean extra spaces and make the input lowercase so "Yes", "YES", or " yes " all work
        answer = input(question).strip().lower()
        if answer in ["yes", "y"]:
            return True
        elif answer in ["no", "n"]:
            return False
        else:
# Warn the user if they type something other than yes or no
            print("Please answer with 'Yes' or 'No'.")
# Start of main program
print("Welcome to professor assistant version 1.0.")
# Get the professor's name and greet them
prof_name = get_name()
greet_professor(prof_name)
# Loop until the professor answers "yes" to creating an exam
while True:
    want_to_create = ask_yes_no(
        "Do you want me to help you create an exam (yes to proceed | no to quit the program)? "
    )
    if want_to_create:
# Exit this loop and move on to exam creation
        break
    else:
# If they say "no", print this message and ask the question again
        print("Professor " + prof_name + " you can't say no because it's the exam time.")
# Main exam-creation loop (runs at least once, and repeats if the user wants another exam)
while True:
# Ask for the question bank file path and load all question-answer pairs
    bank_path = input("Please Enter the Path to the Question Bank: ")
    pairs = exam_builder.load_question_bank(bank_path)
    print("Yes, indeed the path you provided includes questions and answers.")
# Count how many question-answer pairs are available in the loaded bank
    total_pairs = exam_builder.count_items(pairs)
# Validate the requested number of pairs so it is between 1 and total_pairs
    while True:
        count = int(input("How many question-answer pairs do you want to include in your exam? "))
        if count < 1:
            print("Please enter at least 1 pair.")
        elif count > total_pairs:
            print("There are only " + str(total_pairs) + " pairs available. Please enter a smaller number.")
        else:
        # Valid number entered and exit this inner validation loop
            break
# Ask where to save the new exam file
    output_file = input("Where do you want to save your exam? ")
# Randomly pick 'count' pairs and write them to the output file
    selected = exam_builder.select_random_pairs(pairs, count)
    exam_builder.save_exam(output_file, selected)
# Confirm that the exam has been created and saved
    print("Congratulations Professor " + prof_name + ". Your exam is created and saved in " + output_file + ".")
# Ask if the user wants to make another exam
    create_another = ask_yes_no(
            "Do you want me to help you create another exam (Yes to proceed | No to quit the program)? "
        )
# If the user says "no", say goodbye and break out of the main exam loop
    if not create_another:
            print(f"Thank you professor {prof_name}. Have a good day!")
            break
