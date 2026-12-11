# Import Python's built-in random module to pick random questions
import random


# Count how many items are in a list using a simple loop instead of len()
def count_items(items):
    total = 0
    for item in items:
        # Add 1 for each item we visit
        total = total + 1
    return total


# Read a text file and group lines into (question, answer) pairs
def load_question_bank(file_path):
    # Open the question bank file in read mode ("r") and read all lines
    file = open(file_path, "r")
    raw_lines = file.readlines()
    file.close()

    # Remove newline characters and ignore empty lines
    lines = list()
    for line in raw_lines:
        clean_line = line.replace("\n", "").replace("\r", "")
        if clean_line != "":
            lines.append(clean_line)

    # Pair each question line with the answer line right after it
    pairs = list()
    current_question = None
    for line in lines:
        if current_question is None:
            # Store the question and wait for the next line to be its answer
            current_question = line
        else:
            # We have both question and answer, so save the pair and reset
            pairs.append((current_question, line))
            current_question = None

    return pairs


# Pick 'count' unique random (question, answer) pairs without repeating
def select_random_pairs(pairs, count):
    selected = list()
    used_indexes = list()
    # Last valid index is total pairs minus 1 because indexing starts at 0
    max_index = count_items(pairs) - 1
    selected_count = 0

    # Keep picking random indexes until we have enough pairs
    while selected_count < count:
        index = random.randint(0, max_index)
        # Only add this pair if its index has not been used yet
        if index not in used_indexes:
            used_indexes.append(index)
            selected.append(pairs[index])
            selected_count = selected_count + 1

    return selected


# Write the chosen question-answer pairs into a new exam file
def save_exam(file_path, pairs):
    # Open the output file in write mode ("w")
    file = open(file_path, "w")
    for question, answer in pairs:
        # Write the question, then the answer, then a blank line between items
        file.write(question + "\n")
        file.write(answer + "\n\n")
    file.close()