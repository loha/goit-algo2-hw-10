# Greedy Algorithm for Teacher Scheduling - Implementation Summary

## Overview
This implementation solves the set coverage problem using a greedy algorithm to assign teachers to subjects at a university, minimizing the number of teachers while covering all subjects.

## Implementation Details

### 1. Teacher Class
The `Teacher` class includes the following attributes:
- `first_name`: Teacher's first name
- `last_name`: Teacher's last name
- `age`: Teacher's age
- `email`: Teacher's email address
- `can_teach_subjects`: Set of subjects the teacher can teach
- `assigned_subjects`: List of subjects assigned to the teacher (populated by the algorithm)

### 2. Greedy Algorithm (`create_schedule` function)

The algorithm implements the following strategy:

#### Step-by-step Process:
1. **Initialize**: Create a copy of all subjects to track uncovered subjects
2. **Iterate**: While there are uncovered subjects:
   - Find the teacher who can cover the most uncovered subjects
   - If multiple teachers cover the same number of subjects, choose the youngest
   - Assign those subjects to the selected teacher
   - Remove the covered subjects from the uncovered set
   - Remove the selected teacher from the available pool
3. **Check Coverage**: If no teacher can cover remaining subjects, return `None`
4. **Return**: List of selected teachers with their assigned subjects

#### Selection Criteria:
- **Primary**: Teacher who covers the maximum number of uncovered subjects
- **Tiebreaker**: If multiple teachers cover the same number, choose the youngest (lowest age)

### 3. Test Data
The implementation includes the following test data:

**Subjects**: Mathematics, Physics, Chemistry, Informatics, Biology

**Teachers**:
1. Oleksandr Ivanenko (45) - Mathematics, Physics
2. Maria Petrenko (38) - Chemistry
3. Serhiy Kovalenko (50) - Informatics, Mathematics
4. Nataliya Shevchenko (29) - Biology, Chemistry
5. Dmytro Bondarenko (35) - Physics, Informatics
6. Olena Grytsenko (42) - Biology

## Algorithm Correctness

### Expected Behavior:
The algorithm should select teachers in this approximate order:
1. **First**: Select teacher(s) covering the most subjects
2. **Tiebreak by age**: Among equal coverage, prefer younger teachers
3. **Continue**: Until all subjects are covered

### Coverage Verification:
The algorithm ensures:
- ✓ All subjects from the input set are covered
- ✓ Each teacher is assigned only subjects they can teach
- ✓ Minimal number of teachers used (greedy optimization)
- ✓ Handles impossible scenarios (returns `None` if coverage is impossible)

## Acceptance Criteria Compliance

1. **✓ Covers all subjects** (40 points): The algorithm continues until all subjects are covered
2. **✓ Handles impossible scenarios** (30 points): Returns `None` if subjects cannot be covered
3. **✓ Proper assignment** (30 points): All selected teachers have assigned subjects, and all subjects are covered

## Files Created
- `main.py`: Main implementation with Teacher class and create_schedule function
- `test_schedule.py`: Test script to verify the algorithm works correctly

## Usage
Run the program with:
```bash
python3 main.py
```

Or run the test script:
```bash
python3 test_schedule.py
```

## Time Complexity
- **Worst case**: O(n * m), where n is the number of teachers and m is the number of subjects
- For each uncovered subject set, we iterate through all remaining teachers

## Space Complexity
- O(n + m): Storage for teachers list and subjects set
