# Student Management System (SMS) - Dokumentacion i Plote

## Permbledhje e Projektit

**Emri i Projektit:** Student Management System (SMS)
**Lloji:** Aplikacion Web DBMS (Database Management System)
**Teknologjite:**
- **Backend:** Python 3 me Flask Framework
- **Database:** SQLite (sms.db)
- **Frontend:** HTML5, Bootstrap 5.3.2, CSS
- **Arkitektura:** MVC (Model-View-Controller)

---

## Struktura e Folderave dhe Skedareve

```
sms_project/
│
├── app.py                      # Aplikacioni kryesor Flask
├── init_db.py                  # Script per inicializimin e databazes
├── requirements.txt            # Librarite Python te nevojshme
├── sms.db                      # Databaza SQLite (krijohet automatikisht)
├── README.md                   # Udhezime te shkurtra
├── PROJECT_DOCUMENTATION.md   # Ky dokument
│
├── database/                   # Folderi i SQL files
│   ├── schema.sql             # Skema e databazes (CREATE TABLE)
│   ├── seed.sql               # Te dhena fillestare (INSERT)
│   └── managerial_queries.sql # 20 queries per raporte
│
├── templates/                  # HTML Templates (Jinja2)
│   ├── base.html              # Template baze me navbar
│   ├── dashboard.html         # Faqja kryesore me statistika
│   ├── students.html          # Menaxhimi i studenteve
│   ├── courses.html           # Menaxhimi i kurseve
│   ├── enrollments.html       # Menaxhimi i regjistrimeve
│   └── reports.html           # Ekzekutimi i 20 raporteve
│
└── static/                     # Skedare statike
    └── style.css              # CSS custom styling
```

---

## Pershkrimi i Detajuar i Cdo Skedari

### 1. app.py - Aplikacioni Kryesor (407 rreshta)

**Qellimi:** Skedari kryesor qe menaxhon te gjithe logjiken e aplikacionit.

**Perberja:**

| Rreshtat | Funksioni | Pershkrimi |
|----------|-----------|------------|
| 1-11 | Imports & Config | Importon librarite, percakton paths dhe secret key |
| 14-33 | `init_database()` | Inicializon databazen automatikisht nese nuk ekziston |
| 36-40 | `get_db()` | Krijon lidhje me databazen me foreign keys ON |
| 44-195 | `REPORTS` | Dictionary me 20 SQL queries per raporte menaxheriale |
| 199-225 | `dashboard()` | Route "/" - shfaq statistika dhe top studentet |
| 229-266 | `students()` | Route "/students" - CRUD per studentet |
| 270-308 | `courses()` | Route "/courses" - CRUD per kurset |
| 312-375 | `enrollments()` | Route "/enrollments" - CRUD per regjistrimet |
| 379-401 | `reports()` | Route "/reports" - ekzekuton 20 raportet |
| 404-406 | `__main__` | Starton serverin Flask |

**Funksionet Kryesore:**

```python
# Lidhja me databazen
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Mundeson akses me emer kolone
    conn.execute("PRAGMA foreign_keys = ON;")  # Aktivizon foreign keys
    return conn

# Inicializimi automatik i databazes
def init_database():
    # Kontrollon nese tabela 'students' ekziston
    # Nese jo, ekzekuton schema.sql dhe seed.sql
```

**Routes (URL Endpoints):**

| URL | Metoda | Funksioni |
|-----|--------|-----------|
| `/` | GET | Dashboard me statistika |
| `/students` | GET, POST | Lista dhe shtim studentesh |
| `/students/delete/<id>` | POST | Fshirje studenti |
| `/courses` | GET, POST | Lista dhe shtim kursesh |
| `/courses/delete/<id>` | POST | Fshirje kursi |
| `/enrollments` | GET, POST | Lista dhe shtim regjistrimesh |
| `/enrollments/delete/<id>` | POST | Fshirje regjistrimi |
| `/reports` | GET, POST | Ekzekutim raportesh SQL |

---

### 2. init_db.py - Script Inicializimi (29 rreshta)

**Qellimi:** Krijon databazen nga zero duke ekzekutuar schema.sql dhe seed.sql.

```python
def main():
    # Fshin databazen ekzistuese (nese ka)
    if DB_PATH.exists():
        DB_PATH.unlink()

    # Krijon lidhje te re
    conn = sqlite3.connect(DB_PATH)

    # Ekzekuton schema.sql (krijon tabelat)
    run_sql_file(conn, SCHEMA_PATH)

    # Ekzekuton seed.sql (fut te dhenat fillestare)
    run_sql_file(conn, SEED_PATH)
```

**Perdorimi:** `python init_db.py` (opsional - app.py e ben automatikisht)

---

### 3. requirements.txt - Dependencat

```
Flask==3.0.2      # Web framework
Werkzeug>=3.0.0   # WSGI utilities (dependency e Flask)
```

**Instalimi:** `pip install -r requirements.txt`

---

## Folderi database/ - SQL Files

### 4. database/schema.sql - Skema e Databazes (92 rreshta)

**Qellimi:** Definon strukturen e te gjithe tabelave me constraints dhe indexes.

**Tabelat (8 gjithsej):**

#### Tabela 1: departments (Departamentet)
```sql
CREATE TABLE departments (
  department_id TEXT PRIMARY KEY,        -- ID unik (psh: "DEP 202")
  department_name TEXT NOT NULL,         -- Emri i departamentit
  contact_number TEXT                    -- Numri kontaktit
);
```

#### Tabela 2: classrooms (Klasat)
```sql
CREATE TABLE classrooms (
  classroom_id TEXT PRIMARY KEY,         -- ID unik (psh: "CLR 217")
  building TEXT NOT NULL,                -- Ndertesa (A, B, E...)
  room_number TEXT NOT NULL,             -- Numri i dhomes
  capacity INTEGER NOT NULL CHECK (capacity > 0)  -- Kapaciteti
);
```

#### Tabela 3: instructors (Pedagoget)
```sql
CREATE TABLE instructors (
  instructor_id TEXT PRIMARY KEY,        -- ID unik (psh: "INS 202")
  first_name TEXT NOT NULL,              -- Emri
  last_name TEXT NOT NULL,               -- Mbiemri
  email TEXT UNIQUE,                     -- Email unik
  phone TEXT,                            -- Telefoni
  department_id TEXT NOT NULL,           -- FK -> departments
  position TEXT,                         -- Pozicioni
  FOREIGN KEY (department_id) REFERENCES departments(department_id)
    ON UPDATE CASCADE ON DELETE RESTRICT
);
```

#### Tabela 4: students (Studentet)
```sql
CREATE TABLE students (
  student_id INTEGER PRIMARY KEY,        -- ID numerik (psh: 12345)
  first_name TEXT NOT NULL,              -- Emri
  last_name TEXT NOT NULL,               -- Mbiemri
  date_of_birth TEXT NOT NULL,           -- Data lindjes (YYYY-MM-DD)
  gender TEXT NOT NULL CHECK (gender IN ('M','F')),  -- Gjinia
  email TEXT UNIQUE NOT NULL,            -- Email unik
  phone TEXT,                            -- Telefoni
  city TEXT,                             -- Qyteti
  street TEXT,                           -- Adresa
  enrollment_date TEXT                   -- Data regjistrimit
);
```

#### Tabela 5: courses (Kurset)
```sql
CREATE TABLE courses (
  course_id TEXT PRIMARY KEY,            -- ID unik (psh: "CEN 202 DBMS")
  course_name TEXT NOT NULL,             -- Emri i kursit
  credits INTEGER NOT NULL CHECK (credits > 0),  -- Kreditet
  department_id TEXT NOT NULL,           -- FK -> departments
  description TEXT,                      -- Pershkrimi
  FOREIGN KEY (department_id) REFERENCES departments(department_id)
    ON UPDATE CASCADE ON DELETE RESTRICT
);
```

#### Tabela 6: sections (Seksionet)
```sql
CREATE TABLE sections (
  section_id INTEGER PRIMARY KEY AUTOINCREMENT,  -- ID automatik
  course_id TEXT NOT NULL,               -- FK -> courses
  instructor_id TEXT NOT NULL,           -- FK -> instructors
  classroom_id TEXT NOT NULL,            -- FK -> classrooms
  section_type TEXT NOT NULL CHECK (section_type IN ('Theory','Lab')),
  FOREIGN KEY (course_id) REFERENCES courses(course_id),
  FOREIGN KEY (instructor_id) REFERENCES instructors(instructor_id),
  FOREIGN KEY (classroom_id) REFERENCES classrooms(classroom_id),
  UNIQUE(course_id, instructor_id, classroom_id, section_type)
);
```
*Seksioni lidh: Kurs + Pedagog + Klase + Tip (Teori/Lab)*

#### Tabela 7: enrollments (Regjistrimet)
```sql
CREATE TABLE enrollments (
  enrollment_id TEXT PRIMARY KEY,        -- ID unik (psh: "4NJWOF")
  student_id INTEGER NOT NULL,           -- FK -> students
  section_id INTEGER NOT NULL,           -- FK -> sections
  semester INTEGER NOT NULL CHECK (semester >= 1),  -- Semestri
  grade INTEGER NOT NULL CHECK (grade BETWEEN 0 AND 100),  -- Nota
  attendance INTEGER NOT NULL CHECK (attendance BETWEEN 0 AND 100),  -- Prezenca
  enrollment_date TEXT NOT NULL,         -- Data regjistrimit
  FOREIGN KEY (student_id) REFERENCES students(student_id)
    ON UPDATE CASCADE ON DELETE CASCADE,
  FOREIGN KEY (section_id) REFERENCES sections(section_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  UNIQUE(student_id, section_id, semester)  -- Nje student, nje seksion, nje semester
);
```

#### Indexes (6 gjithsej) - Per Performance
```sql
CREATE INDEX idx_students_lastname ON students(last_name);
CREATE INDEX idx_courses_dept ON courses(department_id);
CREATE INDEX idx_sections_course ON sections(course_id);
CREATE INDEX idx_enroll_student ON enrollments(student_id);
CREATE INDEX idx_enroll_section ON enrollments(section_id);
CREATE INDEX idx_enroll_semester ON enrollments(semester);
```

**Diagrama ER (Entity-Relationship):**

```
departments ─────┬───── instructors
     │           │
     │           │
     └───── courses ───── sections ───── enrollments
                              │               │
                              │               │
                         classrooms      students
```

**Relacionet:**
- `departments` 1:N `instructors` (Nje departament ka shume pedagoge)
- `departments` 1:N `courses` (Nje departament ka shume kurse)
- `courses` 1:N `sections` (Nje kurs ka shume seksione)
- `instructors` 1:N `sections` (Nje pedagog jep shume seksione)
- `classrooms` 1:N `sections` (Nje klase perdoret per shume seksione)
- `students` 1:N `enrollments` (Nje student ka shume regjistrme)
- `sections` 1:N `enrollments` (Nje seksion ka shume studente)

---

### 5. database/seed.sql - Te Dhenat Fillestare (42 rreshta)

**Qellimi:** Fut te dhena shembull per testim.

**Te dhenat:**

| Tabela | Sasia | Shembuj |
|--------|-------|---------|
| departments | 2 | DEP 202 - Computer Engineering |
| classrooms | 3 | CLR 217 - Building A, Room A-127 |
| instructors | 2 | INS 202 - Ari Gjeriazi |
| courses | 3 | CEN 202 DBMS, MTH 207 FOP, PHY 101 GP |
| students | 3 | Joe Murphy (12345), Michael Jackson (11234), Mohamed Salah (34566) |
| sections | 3 | Theory dhe Lab sections |
| enrollments | 3 | Me nota: 19, 76, 50 (per testimin e failing students) |

---

### 6. database/managerial_queries.sql - 20 Raportet

**Qellimi:** Permban 20 SQL queries analitike per menaxhimin e te dhenave.

**Lista e Raporteve:**

| # | Emri | Pershkrimi |
|---|------|------------|
| Q1 | Total students | Numri total i studenteve |
| Q2 | Total courses | Numri total i kurseve |
| Q3 | Total enrollments | Numri total i regjistrimeve |
| Q4 | Students by last name | Studentet renditur sipas mbiemrit |
| Q5 | Courses per department | Numri i kurseve per cdo departament |
| Q6 | Average grade per course | Nota mesatare per cdo kurs |
| Q7 | Average grade per student | Nota mesatare per cdo student |
| Q8 | Attendance < 75 | Studentet me prezence nen 75% |
| Q9 | Failing students | Studentet me nota nen 50 |
| Q10 | Top 3 students | 3 studentet me mesataren me te larte |
| Q11 | Enrollment count per course | Numri i regjistrimeve per kurs |
| Q12 | Courses with no enrollments | Kurset pa asnje regjistrimi |
| Q13 | Instructor teaching load | Numri i seksioneve per pedagog |
| Q14 | Average grade per instructor | Nota mesatare per pedagog |
| Q15 | Classroom utilization | Perdorimi i klasave (# seksionesh) |
| Q16 | Students per city | Studentet grupuar sipas qytetit |
| Q17 | Best course | Kursi me noten mesatare me te larte |
| Q18 | Worst course | Kursi me noten mesatare me te ulet |
| Q19 | Semester 1 enrollments | Studentet e regjistruar ne semestrin 1 |
| Q20 | Detailed enrollment report | Raport i plote i regjistrimeve |

**Shembull Query (Q10 - Top 3 Students):**
```sql
SELECT e.student_id, st.first_name, st.last_name,
       ROUND(AVG(e.grade),2) AS avg_grade
FROM enrollments e
JOIN students st ON st.student_id = e.student_id
GROUP BY e.student_id, st.first_name, st.last_name
ORDER BY avg_grade DESC
LIMIT 3;
```

---

## Folderi templates/ - HTML Templates

### 7. templates/base.html - Template Baze (37 rreshta)

**Qellimi:** Template "prind" qe perfshin navbar dhe strukture te perbashket.

**Perberja:**
- HTML5 doctype dhe meta tags
- Bootstrap 5.3.2 CSS (nga CDN)
- Custom CSS (`style.css`)
- Navbar me linqe: Dashboard, Students, Courses, Enrollments, Reports
- Flash messages container (per mesazhe sukses/gabimi)
- `{% block content %}` - ku futen templates femije

**Kodi Kryesor:**
```html
<nav class="navbar navbar-dark bg-dark">
  <a href="{{ url_for('dashboard') }}">Student Management System</a>
  <a href="{{ url_for('students') }}">Students</a>
  <a href="{{ url_for('courses') }}">Courses</a>
  <a href="{{ url_for('enrollments') }}">Enrollments</a>
  <a href="{{ url_for('reports') }}">Reports (20)</a>
</nav>

<!-- Flash Messages -->
{% with messages = get_flashed_messages(with_categories=true) %}
  {% for cat, msg in messages %}
    <div class="alert alert-{{ cat }}">{{ msg }}</div>
  {% endfor %}
{% endwith %}

{% block content %}{% endblock %}
```

---

### 8. templates/dashboard.html - Faqja Kryesore (83 rreshta)

**Qellimi:** Shfaq statistika dhe informacione te pergjithshme.

**Seksionet:**
1. **Statistikat Kryesore** (3 karta):
   - Numri i studenteve
   - Numri i kurseve
   - Numri i regjistrimeve

2. **Nota Mesatare** - Mesatarja e te gjithe notave

3. **Top 5 Studentet** - Tabele me studentet me mesataren me te larte

4. **Project Focus** - Pikat kryesore te projektit

---

### 9. templates/students.html - Menaxhimi i Studenteve (92 rreshta)

**Qellimi:** CRUD (Create, Read, Update, Delete) per studentet.

**Layout:** 2 kolona
- **Kolona majtas (4/12):** Forma per shtim studenti te ri
- **Kolona djathtas (8/12):** Tabela me listen e studenteve

**Fushat e Formes:**
| Fusha | Tipi | Required |
|-------|------|----------|
| Student ID | number | Po |
| First Name | text | Po |
| Last Name | text | Po |
| Date of Birth | date | Po |
| Gender | select (M/F) | Po |
| Email | text | Po |
| Phone | text | Jo |
| City | text | Jo |
| Street | text | Jo |
| Enrollment Date | date | Jo |

---

### 10. templates/courses.html - Menaxhimi i Kurseve (73 rreshta)

**Qellimi:** CRUD per kurset.

**Fushat e Formes:**
| Fusha | Tipi | Required |
|-------|------|----------|
| Course ID | text | Po |
| Course Name | text | Po |
| Credits | number | Po |
| Department | select | Po |
| Description | text | Jo |

---

### 11. templates/enrollments.html - Menaxhimi i Regjistrimeve (88 rreshta)

**Qellimi:** CRUD per regjistrimet e studenteve ne kurse.

**Fushat e Formes:**
| Fusha | Tipi | Required |
|-------|------|----------|
| Enrollment ID | text | Po |
| Student | select | Po |
| Section | select | Po |
| Semester | number | Po |
| Grade (0-100) | number | Po |
| Attendance (0-100) | number | Po |
| Enrollment Date | date | Po |

---

### 12. templates/reports.html - Raportet (50 rreshta)

**Qellimi:** Ekzekutimi dhe shfaqja e 20 raporteve SQL.

**Funksionaliteti:**
1. Dropdown per zgjedhjen e raportit (Q1-Q20)
2. Butoni "Run" per ekzekutim
3. Shfaqja e SQL query qe u ekzekutua
4. Tabele dinamike me rezultatet

---

## Folderi static/ - Skedare Statike

### 13. static/style.css - Stilet Custom (10 rreshta)

```css
body {
  background: #f6f7fb;  /* Sfond gri i lehte */
}

.card-soft {
  border: 1px solid rgba(0,0,0,.06);
  border-radius: 14px;           /* Skajet te rrumbullakosura */
  box-shadow: 0 8px 24px rgba(0,0,0,.05);  /* Hije e lehte */
}

.navbar {
  box-shadow: 0 6px 18px rgba(0,0,0,.12);  /* Hije per navbar */
}

.table {
  margin-bottom: 0;
}
```

---

## Si te Ekzekutohet Projekti

### Hapi 1: Instalimi i Dependencave
```bash
cd sms_project
pip install -r requirements.txt
```

### Hapi 2: Startimi i Aplikacionit
```bash
python app.py
```

### Hapi 3: Hapja ne Browser
```
http://127.0.0.1:5000
```

**Shenim:** Databaza krijohet automatikisht ne startin e pare.

---

## Karakteristikat e Projektit

### 1. Normalizimi (3NF)
- Cdo tabele eshte ne Formen e Trete Normale
- Nuk ka redundance te dhenash
- Foreign keys per integritet referencial

### 2. Constraints (Kufizime)
- `PRIMARY KEY` - Identifikim unik
- `FOREIGN KEY` - Lidhje mes tabelave
- `UNIQUE` - Vlera unike (email)
- `CHECK` - Validim (grade 0-100, gender M/F)
- `NOT NULL` - Fusha te detyrueshme

### 3. Indexes
- 6 indexes per performance ne kerkime te shpeshta
- Optimizojne JOIN dhe WHERE queries

### 4. CRUD Operations
- **C**reate - Shtim recordesh te reja
- **R**ead - Lexim dhe shfaqje
- **U**pdate - (permes fshirjes dhe ri-shtimit)
- **D**elete - Fshirje recordesh

### 5. 20 Managerial Queries
- Statistika agregate (COUNT, AVG, SUM)
- Filtrime (WHERE, HAVING)
- Renditje (ORDER BY)
- Limitime (LIMIT)
- JOIN mes tabelave

---

## Teknologjite e Perdorura

| Teknologji | Versioni | Perdorimi |
|------------|----------|-----------|
| Python | 3.x | Backend logic |
| Flask | 3.0.2 | Web framework |
| SQLite | 3.x | Database |
| Jinja2 | (me Flask) | Template engine |
| Bootstrap | 5.3.2 | CSS framework |
| HTML5 | - | Struktura |
| CSS3 | - | Stilet |

---

## Perfundim

Ky projekt demonstron nje sistem te plote DBMS me:
- **8 tabela** te normalizuara ne 3NF
- **20 queries** analitike per raporte menaxheriale
- **Web interface** moderne me Bootstrap
- **CRUD operations** per menaxhimin e te dhenave
- **Automatic database initialization** per lehtesi perdorimi

Projekti eshte i gatshem per prezantim dhe testim.
