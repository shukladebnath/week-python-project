# College Management System

## Project Overview

This project is a simple College Management System designed to manage
students, lecturers, and courses.

The system focuses on three main areas:

- Students viewing and enrolling in courses
- Lecturers managing courses
- Lecturers viewing students

The project is represented using three UML diagrams:

1. Use Case Diagram
2. Activity Diagram
3. Class Diagram

---

# 1. Use Case Diagram

The Use Case Diagram shows the main interactions between the two actors
in the system: **Student** and **Lecturer**.

## Student

A student can perform the following activities:

### View Courses

The student can view the available courses offered by the college.

### Enroll in Course

The student can select a course and enroll in it.

### View Enrolled Courses

The student can view the courses they have already enrolled in.

## Lecturer

A lecturer can perform the following activities:

### View Courses

The lecturer can view the courses available in the system.

### Manage Course

The lecturer can manage courses, such as adding or removing students
from a course.

### View Students

The lecturer can view the students enrolled in their courses.

---

# 2. Activity Diagram

The Activity Diagram represents the process of a student enrolling in
a course.

## Student Enrollment Scenario

The enrollment process follows these steps:

1. The process starts.
2. The student views the available courses.
3. The student selects a course.
4. The system checks whether the course is available.
5. If the course is unavailable, the system displays:
   **"Course is unavailable"**.
6. If the course is available, the student confirms the enrollment.
7. The system enrolls the student in the selected course.
8. The system displays an enrollment confirmation.
9. The process ends.

This scenario demonstrates how the system handles both successful
and unsuccessful course enrollment.

---

# 3. Class Diagram

The Class Diagram represents the main classes and their relationships
in the College Management System.

## Lecturer

The `Lecturer` class represents a lecturer in the college.

### Attributes

- `ID : int`
- `Name : String`
- `Email Address : String`

### Methods

- `manageCourse() : void`
- `viewStudents() : list<Student>`

A lecturer can teach multiple courses.

---

## Course

The `Course` class represents a course offered by the college.

### Attributes

- `id : int`
- `name : string`
- `description : string`

### Methods

- `addStudent() : void`
- `removeStudent() : void`

A course can have multiple students enrolled in it.

---

## Student

The `Student` class represents a student in the college.

### Attributes

- `ID : int`
- `Name : String`
- `Email Address : String`

### Methods

- `viewCourse() : list<Course>`
- `enrollCourse() : void`

A student can enroll in multiple courses.

---

# 4. Relationships Between Classes

## Lecturer – Course

A lecturer can teach multiple courses.

**Relationship:** `Teaches`

```text
Lecturer 1 -------- M Course