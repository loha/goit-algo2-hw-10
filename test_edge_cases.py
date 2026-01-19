#!/usr/bin/env python3
"""Test script to verify edge cases of the scheduling algorithm."""

from main import Teacher, create_schedule

print("=" * 60)
print("Test 1: Impossible scenario - Missing subject coverage")
print("=" * 60)

# Test with subjects that cannot be fully covered
subjects = {'Mathematics', 'Physics', 'Chemistry', 'History', 'Art'}

teachers = [
    Teacher('John', 'Doe', 30, 'john@example.com', {'Mathematics', 'Physics'}),
    Teacher('Jane', 'Smith', 25, 'jane@example.com', {'Chemistry'}),
]

schedule = create_schedule(subjects, teachers)

if schedule:
    print("✗ UNEXPECTED: Algorithm should have detected impossible coverage")
    for teacher in schedule:
        print(f"{teacher.first_name} {teacher.last_name}: {', '.join(teacher.assigned_subjects)}")
else:
    print("✓ CORRECT: Неможливо покрити всі предмети наявними викладачами.")
    print("   (History and Art cannot be covered by available teachers)")

print()
print("=" * 60)
print("Test 2: Optimal solution with age tiebreaker")
print("=" * 60)

# Test with multiple teachers covering same subjects (age matters)
subjects = {'Math', 'Science'}

teachers = [
    Teacher('Older', 'Teacher', 50, 'older@example.com', {'Math', 'Science'}),
    Teacher('Younger', 'Teacher', 30, 'younger@example.com', {'Math', 'Science'}),
]

schedule = create_schedule(subjects, teachers)

if schedule:
    print("✓ Schedule created:")
    for teacher in schedule:
        print(f"   {teacher.first_name} {teacher.last_name} ({teacher.age} років): {', '.join(teacher.assigned_subjects)}")
    
    if len(schedule) == 1 and schedule[0].first_name == "Younger":
        print("✓ CORRECT: Younger teacher was selected (age tiebreaker works)")
    else:
        print("✗ WARNING: Expected younger teacher to be selected")
else:
    print("✗ UNEXPECTED: Should be able to cover all subjects")

print()
print("=" * 60)
print("Test 3: Original problem verification")
print("=" * 60)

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

if schedule:
    covered = set()
    for teacher in schedule:
        covered.update(teacher.assigned_subjects)
    
    print(f"✓ Teachers used: {len(schedule)}")
    print(f"✓ All subjects covered: {covered == subjects}")
    
    # Verify greedy choice: first teacher should cover most subjects
    if schedule[0].first_name == "Nataliya":
        print("✓ CORRECT: First selection covers Biology & Chemistry (youngest among 2-subject teachers)")
    
    print("\nSelected teachers:")
    for i, teacher in enumerate(schedule, 1):
        print(f"   {i}. {teacher.first_name} {teacher.last_name} ({teacher.age}): {', '.join(sorted(teacher.assigned_subjects))}")
else:
    print("✗ UNEXPECTED: Should be able to cover all subjects")

print()
print("=" * 60)
print("All tests completed!")
print("=" * 60)
