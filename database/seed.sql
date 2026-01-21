PRAGMA foreign_keys = ON;

-- Departments
INSERT INTO departments(department_id, department_name, contact_number) VALUES
('DEP 202', 'Computer Engineering', '5235'),
('DEP 217', 'Computer Engineering', '4444');

-- Classrooms
INSERT INTO classrooms(classroom_id, building, room_number, capacity) VALUES
('CLR 217', 'A', 'A-127', 48),
('CLR 204', 'E', 'E-B30', 24),
('CLR 216', 'A', 'A-131', 48);

-- Instructors
INSERT INTO instructors(instructor_id, first_name, last_name, email, phone, department_id, position) VALUES
('INS 202', 'Ari', 'Gjeriazi', 'agjerazi@epoka.edu.al', '068 000 9999', 'DEP 202', 'Head of department'),
('INS 207', 'Redjola', 'Manaj', 'rmanaj@epoka.edu.al', '067 000 5555', 'DEP 217', 'Teacher');

-- Courses
INSERT INTO courses(course_id, course_name, credits, department_id, description) VALUES
('CEN 202 DBMS', 'DATABASE MANAGEMENT SYSTEMS', 3, 'DEP 202', 'Creating tables in SQL etc.'),
('MTH 207 FOP', 'FUNDAMENTALS OF PROBABILITY', 3, 'DEP 202', 'Probability'),
('PHY 101 GP', 'GENERAL PHYSICS I', 4, 'DEP 202', 'Physics');

-- Students (IDs si në Excel)
INSERT INTO students(student_id, first_name, last_name, date_of_birth, gender, email, phone, city, street, enrollment_date) VALUES
(12345, 'Joe', 'Murphy', '2006-09-27', 'M', 'jmurphy@epoka.edu.al', '068 111 2222', 'Tirana', 'Street 1', '2025-06-10'),
(11234, 'Michael', 'Jackson', '2005-11-19', 'M', 'mjackson24@epoka.edu.al', '069 222 3333', 'Tirana', 'Street 2', '2025-06-10'),
(34566, 'Mohamed', 'Salah', '2004-04-13', 'M', 'msalah23@epoka.edu.al', '069 29 3396', 'Tirana', 'Street 3', '2025-06-10');

-- Sections (Course + Instructor + Type + Classroom)
INSERT INTO sections(course_id, instructor_id, classroom_id, section_type) VALUES
('CEN 202 DBMS', 'INS 202', 'CLR 217', 'Theory'),
('MTH 207 FOP', 'INS 202', 'CLR 204', 'Lab'),
('PHY 101 GP', 'INS 207', 'CLR 216', 'Theory');

-- Enrollments (duhet section_id -> merret sipas inserted order: 1,2,3)
INSERT INTO enrollments(enrollment_id, student_id, section_id, semester, grade, attendance, enrollment_date) VALUES
('4NJWOF', 12345, 1, 1, 19, 100, '2025-06-10'),
('E2JIDN', 11234, 2, 1, 76, 100, '2025-06-10'),
('21DDDD', 34566, 3, 1, 50, 95, '2025-06-10');
