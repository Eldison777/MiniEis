PRAGMA foreign_keys = ON;


CREATE TABLE IF NOT EXISTS departments (
  department_id TEXT PRIMARY KEY,
  department_name TEXT NOT NULL,
  contact_number TEXT
);

CREATE TABLE IF NOT EXISTS classrooms (
  classroom_id TEXT PRIMARY KEY,
  building TEXT NOT NULL,
  room_number TEXT NOT NULL,
  capacity INTEGER NOT NULL CHECK (capacity > 0)
);

CREATE TABLE IF NOT EXISTS instructors (
  instructor_id TEXT PRIMARY KEY,
  first_name TEXT NOT NULL,
  last_name TEXT NOT NULL,
  email TEXT UNIQUE,
  phone TEXT,
  department_id TEXT NOT NULL,
  position TEXT,
  FOREIGN KEY (department_id) REFERENCES departments(department_id)
    ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS students (
  student_id INTEGER PRIMARY KEY,
  first_name TEXT NOT NULL,
  last_name TEXT NOT NULL,
  date_of_birth TEXT NOT NULL,
  gender TEXT NOT NULL CHECK (gender IN ('M','F')),
  email TEXT UNIQUE NOT NULL,
  phone TEXT,
  city TEXT,
  street TEXT,
  enrollment_date TEXT
);                         


CREATE TABLE IF NOT EXISTS courses (
  course_id TEXT PRIMARY KEY,                    
  course_name TEXT NOT NULL,
  credits INTEGER NOT NULL CHECK (credits > 0),
  department_id TEXT NOT NULL,
  description TEXT,
  FOREIGN KEY (department_id) REFERENCES departments(department_id)
    ON UPDATE CASCADE ON DELETE RESTRICT
);

-- Section: connect Course + Instructor + Classroom + type
CREATE TABLE IF NOT EXISTS sections (
  section_id INTEGER PRIMARY KEY AUTOINCREMENT,
  course_id TEXT NOT NULL,
  instructor_id TEXT NOT NULL,
  classroom_id TEXT NOT NULL,
  section_type TEXT NOT NULL CHECK (section_type IN ('Theory','Lab')),
  FOREIGN KEY (course_id) REFERENCES courses(course_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  FOREIGN KEY (instructor_id) REFERENCES instructors(instructor_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  FOREIGN KEY (classroom_id) REFERENCES classrooms(classroom_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  UNIQUE(course_id, instructor_id, classroom_id, section_type)
);

-- Enrollment: 
CREATE TABLE IF NOT EXISTS enrollments (
  enrollment_id TEXT PRIMARY KEY,                 
  student_id INTEGER NOT NULL,
  section_id INTEGER NOT NULL,
  semester INTEGER NOT NULL CHECK (semester >= 1),
  grade INTEGER NOT NULL CHECK (grade BETWEEN 0 AND 100),
  attendance INTEGER NOT NULL CHECK (attendance BETWEEN 0 AND 100),
  enrollment_date TEXT NOT NULL,                  -- YYYY-MM-DD
  FOREIGN KEY (student_id) REFERENCES students(student_id)
    ON UPDATE CASCADE ON DELETE CASCADE,
  FOREIGN KEY (section_id) REFERENCES sections(section_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  UNIQUE(student_id, section_id, semester)
);

-- =SPEED IMPROVEMENT (INDEXES)
CREATE INDEX IF NOT EXISTS idx_students_lastname ON students(last_name);
CREATE INDEX IF NOT EXISTS idx_courses_dept ON courses(department_id);
CREATE INDEX IF NOT EXISTS idx_sections_course ON sections(course_id);
CREATE INDEX IF NOT EXISTS idx_enroll_student ON enrollments(student_id);
CREATE INDEX IF NOT EXISTS idx_enroll_section ON enrollments(section_id);
CREATE INDEX IF NOT EXISTS idx_enroll_semester ON enrollments(semester);
