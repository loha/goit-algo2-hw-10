#!/usr/bin/env python3
"""Test script to verify the scheduling algorithm works correctly."""

from main import Teacher, create_schedule

# Test the algorithm
subjects = {'Mathematics', 'Physics', 'Chemistry', 'Informatics', 'Biology'}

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

schedule = create_schedule(subjects, teachers)

print("=" * 60)
print("Testing the Greedy Algorithm for Teacher Scheduling")
print("=" * 60)
print()

if schedule:
    print("✓ SUCCESS: All subjects covered!")
    print()
    print("Розклад занять:")
    print("-" * 60)
    
    all_covered_subjects = set()
    for teacher in schedule:
        print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
        print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}")
        print()
        all_covered_subjects.update(teacher.assigned_subjects)
    
    print("-" * 60)
    print(f"Total subjects to cover: {subjects}")
    print(f"Covered subjects: {all_covered_subjects}")
    print(f"Number of teachers used: {len(schedule)}")
    
    if all_covered_subjects == subjects:
        print("✓ All subjects successfully covered!")
    else:
        print(f"✗ Missing subjects: {subjects - all_covered_subjects}")
else:
    print("✗ FAILED: Неможливо покрити всі предмети наявними викладачами.")
