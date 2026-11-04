from pathlib import Path
import csv
GRADES_FILE = Path(__file__).resolve().parent /"grades.csv"

TEST_WEIGHT = 0.3
EXAM_WEIGHT = 0.3
DISCUSSION_WEIGHT = 0.2
PROJECT_WEIGHT = 0.2


def main():
    """Read the grades file, compute each student's weighted final
    grade, and print a summary of how many students fall into each
    grade range.

    # TODO - Read GRADES_FILE and build a list of each student's
    #        weighted final grade (skip the header row, and use
    #        process_row() to do the per-student work).
    # TODO - Pass that list to analyze_grade() to print the summary.
    # TODO - Use try/except to handle a missing file and any other
    #        errors that can occur while reading or processing it.
    """
    try:
        weight_final_list = []
 
        with open(GRADES_FILE, 'r', newline='') as grades_file:
            reader = csv.reader(grades_file)
            next(reader)  # Skip the header row.
 
            for row in reader:
                if row:  # Ignore any blank lines.
                    weight_final_list.append(process_row(row))
 
        analyze_grade(weight_final_list)
    except FileNotFoundError:
        print(f"Could not find '{GRADES_FILE}'.")
    except StopIteration:
        print(f"'{GRADES_FILE}' is empty.")
    except (ValueError, IndexError) as error:
        print(f"'{GRADES_FILE}' contains a row in the wrong format: {error}")
    except OSError as error:
        print(f"Could not read '{GRADES_FILE}': {error}")    

def process_row(row):
    """Given one row from the grades file, return that student's
    weighted final grade (bypass the Name and StudentID columns)."""
    # TODO - Implement this function.

    scores = [float(score) for score in row[2:]]

    test_avg = average_subject(scores[0:4])
    exam_avg = average_subject(scores[4:6])
    discussion_avg = average_subject(scores[6:8])
    project_score = scores[8]
 
    return weight_final(test_avg, exam_avg, discussion_avg, project_score)

def average_subject(subject_list):
    """Return the average of the scores in subject_list."""
    # TODO - Implement this function.

    return sum(subject_list) / len(subject_list)


def weight_final(test_avg, exam_avg, discussion_avg, project_score):
    """Return a student's weighted final grade, combining the test,
    exam, discussion, and project scores using the weight constants
    declared above."""
    # TODO - Implement this function.

    return (test_avg * TEST_WEIGHT
            + exam_avg * EXAM_WEIGHT
            + discussion_avg * DISCUSSION_WEIGHT
            + project_score * PROJECT_WEIGHT)

def analyze_grade(weight_final_list):
    """Count and print how many students fall into each grade range:
    90 or above, 80-89, 70-79, 60-69, and below 60."""
    # TODO - Implement this function.

    count_90_up = 0
    count_80s = 0
    count_70s = 0
    count_60s = 0
    count_below_60 = 0
 
    for grade in weight_final_list:
        if grade >= 90:
            count_90_up += 1
        elif grade >= 80:
            count_80s += 1
        elif grade >= 70:
            count_70s += 1
        elif grade >= 60:
            count_60s += 1
        else:
            count_below_60 += 1
 
    print(f"90 and above: {count_90_up}")
    print(f"80-89: {count_80s}")
    print(f"70-79: {count_70s}")
    print(f"60-69: {count_60s}")
    print(f"Below 60: {count_below_60}")

if __name__ == "__main__":
    main()
