-- Q1: Total students
SELECT COUNT(*) AS total_students FROM students;

-- Q2: Total courses
SELECT COUNT(*) AS total_courses FROM courses;

-- Q3: Total enrollments
SELECT COUNT(*) AS total_enrollments FROM enrollments;

-- Q4: Students list ordered by last name
SELECT student_id, first_name, last_name, email FROM students ORDER BY last_name;

-- Q5: Courses per department
SELECT d.department_id, d.department_name, COUNT(c.course_id) AS course_count
FROM departments d
LEFT JOIN courses c ON c.department_id = d.department_id
GROUP BY d.department_id, d.department_name;

-- Q6: Average grade per course
SELECT s.course_id, c.course_name, ROUND(AVG(e.grade),2) AS avg_grade
FROM enrollments e
JOIN sections s ON s.section_id = e.section_id
JOIN courses c ON c.course_id = s.course_id
GROUP BY s.course_id, c.course_name;

-- Q7: Average grade per student
SELECT e.student_id, st.first_name, st.last_name, ROUND(AVG(e.grade),2) AS avg_grade
FROM enrollments e
JOIN students st ON st.student_id = e.student_id
GROUP BY e.student_id, st.first_name, st.last_name
ORDER BY avg_grade DESC;

-- Q8: Students with attendance < 75
SELECT e.student_id, st.first_name, st.last_name, e.attendance
FROM enrollments e
JOIN students st ON st.student_id = e.student_id
WHERE e.attendance < 75;

-- Q9: Students failing (grade < 50)
SELECT e.student_id, st.first_name, st.last_name, e.grade
FROM enrollments e
JOIN students st ON st.student_id = e.student_id
WHERE e.grade < 50;

-- Q10: Top 3 students by average grade
SELECT e.student_id, st.first_name, st.last_name, ROUND(AVG(e.grade),2) AS avg_grade
FROM enrollments e
JOIN students st ON st.student_id = e.student_id
GROUP BY e.student_id, st.first_name, st.last_name
ORDER BY avg_grade DESC
LIMIT 3;

-- Q11: Enrollment count per course
SELECT s.course_id, c.course_name, COUNT(*) AS enroll_count
FROM enrollments e
JOIN sections s ON s.section_id = e.section_id
JOIN courses c ON c.course_id = s.course_id
GROUP BY s.course_id, c.course_name
ORDER BY enroll_count DESC;

-- Q12: Courses with no enrollments
SELECT c.course_id, c.course_name
FROM courses c
LEFT JOIN sections s ON s.course_id = c.course_id
LEFT JOIN enrollments e ON e.section_id = s.section_id
GROUP BY c.course_id, c.course_name
HAVING COUNT(e.enrollment_id) = 0;

-- Q13: Instructor teaching load (#sections)
SELECT i.instructor_id, i.first_name, i.last_name, COUNT(s.section_id) AS sections_count
FROM instructors i
LEFT JOIN sections s ON s.instructor_id = i.instructor_id
GROUP BY i.instructor_id, i.first_name, i.last_name;

-- Q14: Average grade per instructor
SELECT i.instructor_id, i.first_name, i.last_name, ROUND(AVG(e.grade),2) AS avg_grade
FROM enrollments e
JOIN sections s ON s.section_id = e.section_id
JOIN instructors i ON i.instructor_id = s.instructor_id
GROUP BY i.instructor_id, i.first_name, i.last_name;

-- Q15: Classroom utilization (#sections per classroom)
SELECT cl.classroom_id, cl.building, cl.room_number, COUNT(s.section_id) AS sections_count
FROM classrooms cl
LEFT JOIN sections s ON s.classroom_id = cl.classroom_id
GROUP BY cl.classroom_id, cl.building, cl.room_number
ORDER BY sections_count DESC;

-- Q16: Students per city
SELECT city, COUNT(*) AS students_count
FROM students
GROUP BY city
ORDER BY students_count DESC;

-- Q17: Best course (highest average grade)
SELECT s.course_id, c.course_name, ROUND(AVG(e.grade),2) AS avg_grade
FROM enrollments e
JOIN sections s ON s.section_id = e.section_id
JOIN courses c ON c.course_id = s.course_id
GROUP BY s.course_id, c.course_name
ORDER BY avg_grade DESC
LIMIT 1;

-- Q18: Worst course (lowest average grade)
SELECT s.course_id, c.course_name, ROUND(AVG(e.grade),2) AS avg_grade
FROM enrollments e
JOIN sections s ON s.section_id = e.section_id
JOIN courses c ON c.course_id = s.course_id
GROUP BY s.course_id, c.course_name
ORDER BY avg_grade ASC
LIMIT 1;

-- Q19: Students enrolled in a specific semester (semester=1)
SELECT e.student_id, st.first_name, st.last_name, e.semester
FROM enrollments e
JOIN students st ON st.student_id = e.student_id
WHERE e.semester = 1;

-- Q20: Detailed enrollment report (student + course + instructor + room)
SELECT
  e.enrollment_id,
  st.student_id,
  st.first_name || ' ' || st.last_name AS student_name,
  c.course_id,
  c.course_name,
  i.instructor_id,
  i.first_name || ' ' || i.last_name AS instructor_name,
  cl.classroom_id,
  cl.building || '-' || cl.room_number AS room,
  s.section_type,
  e.semester,
  e.grade,
  e.attendance,
  e.enrollment_date
FROM enrollments e
JOIN students st ON st.student_id = e.student_id
JOIN sections s ON s.section_id = e.section_id
JOIN courses c ON c.course_id = s.course_id
JOIN instructors i ON i.instructor_id = s.instructor_id
JOIN classrooms cl ON cl.classroom_id = s.classroom_id
ORDER BY e.enrollment_date DESC;
