# Визначення класу Teacher
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        """
        Initialize a Teacher object.
        
        Args:
            first_name (str): Teacher's first name
            last_name (str): Teacher's last name
            age (int): Teacher's age
            email (str): Teacher's email address
            can_teach_subjects (set): Set of subjects the teacher can teach
        """
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = []


def create_schedule(subjects, teachers):
    """
    Create a schedule using a greedy algorithm for the set coverage problem.
    
    The algorithm:
    1. At each step, select the teacher who can cover the most uncovered subjects
    2. If there are multiple candidates, choose the youngest one
    3. Repeat until all subjects are covered or no more progress can be made
    
    Args:
        subjects (set): Set of all subjects that need to be covered
        teachers (list): List of Teacher objects
        
    Returns:
        list: List of teachers assigned to subjects, or None if impossible to cover all
    """
    # Create a copy of subjects to track uncovered subjects
    uncovered_subjects = subjects.copy()
    
    # List to store selected teachers
    selected_teachers = []
    
    # Continue until all subjects are covered
    while uncovered_subjects:
        best_teacher = None
        best_coverage = set()
        
        # Find the teacher who can cover the most uncovered subjects
        for teacher in teachers:
            # Calculate how many uncovered subjects this teacher can teach
            coverage = teacher.can_teach_subjects & uncovered_subjects
            
            # Select this teacher if:
            # 1. They cover more subjects than the current best, OR
            # 2. They cover the same number but are younger
            if len(coverage) > 0:
                if (best_teacher is None or 
                    len(coverage) > len(best_coverage) or 
                    (len(coverage) == len(best_coverage) and teacher.age < best_teacher.age)):
                    best_teacher = teacher
                    best_coverage = coverage
        
        # If no teacher can cover any remaining subjects, it's impossible
        if best_teacher is None:
            return None
        
        # Assign the subjects to the best teacher
        best_teacher.assigned_subjects = list(best_coverage)
        
        # Add the teacher to the schedule
        selected_teachers.append(best_teacher)
        
        # Remove covered subjects from uncovered set
        uncovered_subjects -= best_coverage
        
        # Remove the selected teacher from the available pool
        teachers.remove(best_teacher)
    
    return selected_teachers


if __name__ == '__main__':
    # Множина предметів
    subjects = {'Mathematics', 'Physics', 'Chemistry', 'Informatics', 'Biology'}
    
    # Створення списку викладачів
    teachers = [
        Teacher('Oleksandr', 'Ivanenko', 45, 'o.ivanenko@example.com', 
                {'Mathematics', 'Physics'}),
        Teacher('Maria', 'Petrenko', 38, 'm.petrenko@example.com', 
                {'Chemistry'}),
        Teacher('Serhiy', 'Kovalenko', 50, 's.kovalenko@example.com', 
                {'Informatics', 'Mathematics'}),
        Teacher('Nataliya', 'Shevchenko', 29, 'n.shevchenko@example.com', 
                {'Biology', 'Chemistry'}),
        Teacher('Dmytro', 'Bondarenko', 35, 'd.bondarenko@example.com', 
                {'Physics', 'Informatics'}),
        Teacher('Olena', 'Grytsenko', 42, 'o.grytsenko@example.com', 
                {'Biology'})
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
