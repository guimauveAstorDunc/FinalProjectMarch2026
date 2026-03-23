"""
    Run Command:
python -m unittest -v tests/test_models.py
"""
import warnings
warnings.filterwarnings("ignore")

from datetime import datetime, timedelta
from app import create_app, db
from app.main.models import Application, Instructor, InstructorData, PastPosition, Position, Student, Major, Course, CourseSection, ProgramLanguage, User, load_user
from config import Config
import sqlalchemy as sqla
import unittest

class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite://'

class TestModels(unittest.TestCase):
    def add_majors(self):
        query = sqla.select(Major)
        if db.session.scalars(query).first() is None:
            majors = [{'name':'CS','department':'Computer Science'},
            {'name':'DS','department':'Computer Science'},
            {'name':'RBE','department':'Robotics Engineering'},
            {'name':'ME','department':'Mechanical Engineering'}, 
            {'name':'MATH','department': 'Mathematics'},
            {'name':'WR','department': 'Writing'}  ]
            for m in majors:
                db.session.add(Major(name = m['name'],department = m['department'] ))
            db.session.commit()
    
    def add_programs(self):
        query = sqla.select(ProgramLanguage)
        if db.session.scalars(query).first() is None:
            programs = [{'name':'Python'},
            {'name':'Java'},
            {'name':'C++'},
            {'name':'JavaScript'}, 
            {'name':'C#'},
            {'name':'HTML'}  ]
            for p in programs:
                db.session.add(ProgramLanguage(name = p['name'] ))
            db.session.commit()
    
    def add_instructorData(self):
        query = sqla.select(InstructorData)
        if db.session.scalars(query).first() is None:
            instructors = [{'firstname':'Greg','lastname':'Bleb Sr.','email':'gregbleb2319@gmail.com', 'has_real_email':True},
            {'firstname':'John','lastname':'Smith','email':'jsmith@wpi.edu', 'has_real_email':False},
            {'firstname':'Sally','lastname':'Jones','email':'sjones@wpi.edu', 'has_real_email':False},
            {'firstname':'George','lastname':'Fletcher','email':'gfletcher@wpi.edu', 'has_real_email':False},
            {'firstname':'Jane','lastname':'Johnson','email':'jjohnson@wpi.edu', 'has_real_email':False},
            {'firstname':'Miguel','lastname':'Swanson','email':'mswanson@wpi.edu', 'has_real_email':False}]
            for i in instructors:
                db.session.add(InstructorData(firstname=i['firstname'], lastname=i['lastname'], email=i['email'], has_real_email=i['has_real_email']))
            db.session.commit()
    
    def add_courses(self):
        query = sqla.select(Course)
        if db.session.scalars(query).first() is None:
            instructors = [{'major_id':'1','coursenum':'3431','title':'Databases'},
                {'major_id':'3','coursenum':'1001','title':'Introduction to Robotics'},
                {'major_id':'4','coursenum':'3411','title':'Intermediate Fluid Mechanics'},
                {'major_id':'1','coursenum':'2011','title':'Introduction to Machine Code and Assembly Language'},
                {'major_id':'5','coursenum':'2071','title':'Matrices and Linear Algebra I'},
                {'major_id':'5','coursenum':'2022','title':'Discrete Mathematics'},
                {'major_id':'6','coursenum':'1010','title':'Elements of Writing'}  ]
            for i in instructors:
                db.session.add(Course(major_id = i['major_id'],coursenum = i['coursenum'],title = i['title'] ))
            db.session.commit()

    def setUp(self):
        self.app = create_app(TestConfig)
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()
        self.add_majors(); self.add_programs(); self.add_instructorData(); self.add_courses()
        self.greg_sr_factory(); self.greg_jr_factory(); self.jsmith_factory()
        self.section_factory('01'); self.section_factory('02')
        self.position_factory(); self.application_factory()
        self.past_plaship_factory()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    # Create User Helper Functions
    @staticmethod
    def new_student(uname, passwrd, first, last, email, wpi_id, gpa):
        student = Student(username=uname, firstname=first, lastname=last, email=email, wpi_id=wpi_id, gpa=gpa)
        student.set_password(passwrd)
        db.session.add(student); db.session.commit()
        return student
    @staticmethod
    def new_instr(username, email, firstname, lastname, password):
        instr = Instructor(username=username, email=email, firstname=firstname, lastname=lastname)
        instr.set_password(password)
        db.session.add(instr)
        db.session.commit()
        return instr
    
    @staticmethod
    def make_new_application(stdnt, pos, grade_taken, prev_instr, term, served_huh, term_served):
        return Application(status = 'Pending',
                           applicant_id = stdnt.id,
                           position_id = pos.id,
                           prev_grade = grade_taken,
                           prev_instructor = prev_instr,
                           term_enrolled = term,
                           served_as_pla = served_huh,
                           served_term = term_served,
                           applicant = stdnt,
                           position = pos)
    
    @staticmethod
    def greg_sr_factory():
        preActiveData = db.session.get(InstructorData, 1)
        return TestModels.new_instr('gregSr',
                                   preActiveData.email,
                                   preActiveData.firstname,
                                   preActiveData.lastname,
                                   '123')
    @staticmethod
    def jsmith_factory():
        preActiveData = db.session.get(InstructorData, 2)
        return TestModels.new_instr('jsmith',
                                   preActiveData.email,
                                   preActiveData.firstname,
                                   preActiveData.lastname,
                                   '123')
    @staticmethod
    def greg_jr_factory():
        return TestModels.new_student('greg', '123', 'Greg', 'Bleb', 'greg@wpi.edu', 314159265, 3.5)

    @staticmethod
    def section_factory(section):
        gregSr = load_user(1)
        softEng = db.session.get(Course, 1)
        section = CourseSection(section = section,
                                term = 'C26',
                                course_id = softEng.id,
                                instructor_id = gregSr.id,
                                course = softEng,
                                instructor = gregSr)
        db.session.add(section); db.session.commit()
        return section
    
    @staticmethod
    def position_factory():
        softEng01 = TestModels.soft_eng_section_01()
        softEng = TestModels.soft_eng_class()
        position = Position(major_id = softEng.id,
                            section_id = softEng01.id,
                            plas_needed = 5,
                            hours_per_week = 20,
                            min_GPA = 3.50,
                            same_instructor_requirement = False)
        db.session.add(position); db.session.commit()
        return position
    
    @staticmethod
    def application_factory():
        gregJr = TestModels.greg_jr()
        position = TestModels.soft_eng_01_position()
        application = Application(status = 'Pending',
                                  applicant_id = gregJr.id,
                                  position_id = position.id,
                                  prev_grade = 'A',
                                  prev_instructor = 'Sakire Arslan Ay',
                                  term_enrolled = 'C26',
                                  served_as_pla = False,
                                  served_term = '',
                                  applicant = gregJr,
                                  position = position)
        db.session.add(application); db.session.commit()
        return application
    
    @staticmethod
    def past_plaship_factory():
        gregJr = TestModels.greg_jr()
        course = TestModels.elmts_of_writing_class()
        instr = TestModels.jsmith()
        pastposition = PastPosition(course_id = course.id,
                                    instructor_id = instr.id,
                                    student_id = gregJr.id,
                                    term = 'D12',
                                    student = gregJr,
                                    course = course,
                                    instructor = instr)
        db.session.add(pastposition); db.session.commit()
        return pastposition
    
    @staticmethod
    def cs_major():
        return db.session.get(Major,1)
    @staticmethod
    def soft_eng_class():
        return db.session.get(Course,1)
    @staticmethod
    def elmts_of_writing_class():
        return db.session.get(Course,7)
    @staticmethod
    def greg_sr():
        return load_user(1)
    @staticmethod
    def greg_jr():
        return load_user(2)
    @staticmethod
    def jsmith():
        return load_user(3)
    @staticmethod
    def soft_eng_section_01():
        return db.session.get(CourseSection,1)
    @staticmethod
    def soft_eng_section_02():
        return db.session.get(CourseSection,2)
    @staticmethod
    def soft_eng_01_position():
        return db.session.get(Position,1)
    @staticmethod
    def soft_eng_01_greg_jr_application():
        return db.session.get(Application,1)
    @staticmethod
    def python_lang():
        return db.session.get(ProgramLanguage,1)
    @staticmethod
    def past_plaship_for_wr():
        return db.session.get(PastPosition,1)
    
    def test_user_loader(self):
        user = load_user(2)
        self.assertTrue(user.firstname == 'Greg')
        self.assertTrue(user.user_type == 'Student')
        self.assertFalse(user.username == 'jsmith')

    # Predefined Lists Tests
    def test_predefined_majors(self):
        firstMajor = db.session.get(Major, 1)
        self.assertTrue(firstMajor is not None, "The CS Major was never created.")
        self.assertTrue(firstMajor.name == 'CS', "The Predefined Majors list WAS created, but CS was not the first major for some reason.")
    def test_predefined_courses(self):
        firstCourse = db.session.get(Course, 1)
        self.assertTrue(firstCourse is not None, "The Databases Course was never created.")
        self.assertTrue(firstCourse.title == 'Databases', "The Predefined Courses list WAS created, but Databases was not the first course for some reason.")
    def test_predefined_program_langs(self):
        firstLang = db.session.get(ProgramLanguage, 1)
        self.assertTrue(firstLang is not None, "The Python ProgrammingLanguage object was never created.")
        self.assertTrue(firstLang.name == 'Python', "The Predefined ProgramLanguages list WAS created, but Python was not the first language for some reason.")
    
    def test_user_is_student(self):
        gregSr = load_user(1); gregJr = load_user(2)
        self.assertTrue(gregJr.is_student())
        self.assertFalse(gregSr.is_student())
    
    def test_user_is_instructor(self):
        gregSr = load_user(1); gregJr = load_user(2)
        self.assertTrue(gregSr.is_instructor())
        self.assertFalse(gregJr.is_instructor())

    def test_student_password_hashing(self):
        s : Student = self.new_student('john', 'covid', 'John', 'Yates', 'john@wpi.edu', 415926535, 2.84)
        self.assertFalse(s.check_password('flu'))
        self.assertTrue(s.check_password('covid'))
    
    def test_instr_password_hashing(self):
        # jsmith Instructor Data
        gregSr = load_user(1)
        self.assertFalse(gregSr.check_password('whycovid'))
        self.assertTrue(gregSr.check_password('123'))
    
    def test_student_id_identified_correctly(self):
        stdnt = TestModels.greg_jr()
        self.assertEqual(stdnt.id, 2, "Each instance of greg_jr_factory keeps a new Greg.")
    
    def test_student_repr(self):
        stdnt = TestModels.greg_jr()
        actual = f"{stdnt}"
        expected = '<Student id: 2 - name: Greg Bleb - wpi_id: 314159265>'
        self.assertEqual(actual, expected, "Student __repr__ Function did not Produce Expected Output.")
    
    def test_student_no_pla_no_applications(self):
        stdnt : Student = TestModels.greg_jr()
        self.assertFalse(stdnt.has_position())
    
    def test_student_no_accepted_applications(self):
        stdnt : Student = TestModels.greg_jr()
        app : Application = TestModels.soft_eng_01_greg_jr_application()
        stdnt.applications.add(app)
        db.session.commit()
        self.assertFalse(stdnt.has_position())
    
    def test_student_current_plaship(self):
        stdnt : Student = TestModels.greg_jr()
        app : Application = TestModels.soft_eng_01_greg_jr_application()
        app.assign_applicant()
        self.assertTrue(stdnt.has_position())
    
    def test_student_get_majors(self):
        stdnt : Student = TestModels.greg_jr()
        compSci : Major = TestModels.cs_major()
        stdnt.majors_of_student.add(compSci); db.session.commit()

        actual = stdnt.get_majors()[0].department; expected = 'Computer Science'
        self.assertEqual(actual, expected)
    
    def test_student_get_program(self):
        stdnt : Student = TestModels.greg_jr()
        program_lang : ProgramLanguage = TestModels.python_lang()
        stdnt.programs_of_student.add(program_lang); db.session.commit()

        actual = stdnt.get_program()[0].name; expected = 'Python'
        self.assertEqual(actual, expected)
    
    def test_student_get_past_plaships(self):
        stdnt : Student = TestModels.greg_jr()
        pastPLAship : PastPosition = TestModels.past_plaship_for_wr()
        stdnt.past_plaships.add(pastPLAship); db.session.commit()

        actual = stdnt.get_past_plaships()[0].course.get_formal_name(); expected = 'WR 1010 - "Elements of Writing"'
        self.assertEqual(actual, expected)
        actual = stdnt.get_past_plaships()[0].term; expected = 'D12'
        self.assertEqual(actual, expected)
    
    def test_student_get_applications(self):
        stdnt : Student = TestModels.greg_jr()
        app : Application = TestModels.soft_eng_01_greg_jr_application()

        actual = f"{stdnt.get_applications()[0]}"; expected = '<Application 1 - Applicant: greg - Section: CS 3431 - 01 Databases - C26>'
        self.assertEqual(actual, expected)
    
    def test_instr_repr(self):
        instr : Instructor = TestModels.greg_sr()
        actual = f"{instr}"; expected = '<Instructor id: 1 - name: Greg Bleb Sr.>'
        self.assertEqual(actual, expected, "Instructor __repr__ Function did not Produce Expected Output.")
    
    def test_instr_get_sections(self):
        instr : Instructor = TestModels.greg_sr()
        section : CourseSection = TestModels.soft_eng_section_01()
        instr.sections.add(section)
        db.session.commit()
        
        actual = f"{instr.get_sections()[0]}"; expected = '<CourseSection 1 - CS 3431 - 01 Databases - C26>'
        self.assertEqual(actual, expected)
    
    def test_instr_get_positions_single_pos(self):
        instr : Instructor = TestModels.greg_sr()
        actual = f"{instr.get_positions()[0]}"; expected = '<Position 1 - Course Section: CS 3431 - 01 Databases - C26>'
        self.assertEqual(actual, expected)
    
    def test_instrdata_repr(self):
        gregSr_data : InstructorData = db.session.get(InstructorData, 1)
        actual = f"{gregSr_data}"; expected = '<InstructorData 1 - Name: Greg Bleb Sr. - Email: gregbleb2319@gmail.com>'
        self.assertEqual(actual, expected)
    
    """
        From Casey: this is where I would have put the email verification test seen below,
            but the problem was that I simply couldn't figure out how to make this work,
            because I kept getting the following error:

                {'verify_email':self.id, 'exp':time()+expires_in},
                                ^^^^^^^
                AttributeError: 'str' object has no attribute 'id'
            
            communicating that for some reason,
            the get_verify_email_token() function was trying to read the id of a str object,
            even though I'm explicitly calling the function with an object of the InstructorData type.

    def test_email_verification_token(self):
        gregSr_data : InstructorData = db.session.get(InstructorData, 1)
        token = gregSr_data.get_verify_email_token()
        self.assertIsNotNone(InstructorData.get_verify_email_token(token))
    """

    def test_major_repr(self):
        compSci : Major = TestModels.cs_major()
        actual = f"{compSci}"; expected = '<Major id: 1 - name: CS - department: Computer Science>'
        self.assertEqual(actual, expected)
    
    def test_major_get_name(self):
        compSci : Major = TestModels.cs_major()
        actual = f"{compSci.get_name()}"; expected = 'CS'
        self.assertEqual(actual, expected)
    
    def test_major_get_department(self):
        compSci : Major = TestModels.cs_major()
        actual = f"{compSci.get_department()}"; expected = 'Computer Science'
        self.assertEqual(actual, expected)
    
    def test_major_get_courses(self):
        compSci : Major = TestModels.cs_major()
        actual = f"{compSci.get_courses()[0].get_formal_name()}"; expected = 'CS 3431 - "Databases"'
        self.assertEqual(actual, expected)
    
    def test_major_get_students(self):
        compSci : Major = TestModels.cs_major()
        stdnt : Student = TestModels.greg_jr()
        compSci.students_in_major.add(stdnt); db.session.commit()

        actual = f"{compSci.get_students()[0].username}"; expected = 'greg'
        self.assertEqual(actual, expected)
    
    def test_course_repr(self):
        softEng : Course = TestModels.soft_eng_class()
        actual = f"{softEng}"; expected = '<Course id: 1 - coursenum: 3431 - title: Databases>'
        self.assertEqual(actual, expected)
    
    def test_course_get_coursenum(self):
        softEng : Course = TestModels.soft_eng_class()
        actual = f"{softEng.get_coursenum()}"; expected = '3431'
        self.assertEqual(actual, expected)
    def test_course_get_title(self):
        softEng : Course = TestModels.soft_eng_class()
        actual = f"{softEng.get_title()}"; expected = 'Databases'
        self.assertEqual(actual, expected)
    def test_course_get_major(self):
        softEng : Course = TestModels.soft_eng_class()
        actual = f"{softEng.get_major()}"; expected = '<Major id: 1 - name: CS - department: Computer Science>'
        self.assertEqual(actual, expected)
    def test_course_get_sections(self):
        softEng : Course = TestModels.soft_eng_class()
        actual = f"{softEng.get_sections()[0]}"; expected = '<CourseSection 1 - CS 3431 - 01 Databases - C26>'
        self.assertEqual(actual, expected)
    def test_course_get_formal_name(self):
        softEng : Course = TestModels.soft_eng_class()
        actual = f"{softEng.get_formal_name()}"; expected = 'CS 3431 - "Databases"'
        self.assertEqual(actual, expected)
    
    def test_coursesection_add_to_parents(self):
        section3 = TestModels.section_factory('03')
        softEng = TestModels.soft_eng_class()
        section3.add_section_to_parents()
        db.session.commit()
        self.assertTrue(section3 in softEng.get_sections())
    
    def test_coursesection_get_positions(self):
        section1 = TestModels.soft_eng_section_01(); section2 = TestModels.soft_eng_section_02()
        cs_major = TestModels.cs_major()
        pos = Position(major_id = cs_major.id,
                       section_id = section1.id,
                       plas_needed = 5,
                       hours_per_week = 20,
                       min_GPA = 3.50,
                       same_instructor_requirement = False,
                       preferred_major = cs_major,
                       section = section1)
        section1.positions.add(pos)
        db.session.add(pos)
        self.assertTrue(pos in section1.get_positions(), "The Position object was NOT correctly added to the list of CS 3431-C26-01's positions.")
        self.assertFalse(pos in section2.get_positions(), "The Position object was erroneously added to the list of CS 3431-C26-02's positions.")
    
    def test_programlang_repr(self):
        lang : ProgramLanguage = TestModels.python_lang()
        actual = f"{lang}"; expected = '<ProgramLanguage 1 - Python>'
        self.assertEqual(actual, expected)
    
    def test_programlang_get_students(self):
        lang : ProgramLanguage = TestModels.python_lang()
        stdnt : Student = TestModels.greg_jr()
        lang.students_in_program.add(stdnt); db.session.commit()
        self.assertTrue(stdnt in lang.get_students())
    
    def test_programlang_get_positions(self):
        lang : ProgramLanguage = TestModels.python_lang()
        pos : Position = TestModels.soft_eng_01_position()
        lang.positions_in_program.add(pos); db.session.commit()
        self.assertTrue(pos in lang.get_positions())
    
    def test_pastposition_repr(self):
        pastPlaship : PastPosition = TestModels.past_plaship_for_wr()
        actual = f"{pastPlaship}"; expected = '<PastPosition id: 1 - Course: WR 1010 - "Elements of Writing" - Instructor: jsmith Student: greg>'
        self.assertEqual(actual, expected)
    
    def test_position_student_already_applied_false(self):
        pos : Position = TestModels.soft_eng_01_position()
        self.assertFalse(pos.student_already_applied(1))
    
    def test_position_student_already_applied_true(self):
        pos : Position = TestModels.soft_eng_01_position()
        stdnt : Student = TestModels.greg_jr(); app : Application = TestModels.soft_eng_01_greg_jr_application()
        stdnt.applications.add(app)
        app.assign_applicant()
        db.session.commit()
        self.assertTrue(pos.student_already_applied(2))
    
    def test_position_get_all_applications(self):
        pos : Position = TestModels.soft_eng_01_position()
        stdnt : Student = TestModels.greg_jr()
        actual = pos.get_all_applications()[0]; expected = pos.get_application(stdnt.id)
        self.assertEqual(actual, expected)
    
    def test_position_get_langs(self):
        pos : Position = TestModels.soft_eng_01_position()
        actual = pos.get_langs(); expected = []
        self.assertEqual(actual, expected)
        pos.expected_programming_langs.add(TestModels.python_lang()); db.session.commit()
        actual = pos.get_langs()[0].name; expected = 'Python'
        self.assertEqual(actual, expected)
    
    def test_position_get_plas(self):
        pos : Position = TestModels.soft_eng_01_position()
        stdnt : Student = TestModels.greg_jr()
        actual = pos.get_plas(); expected = []
        self.assertEqual(actual, expected)
        pos.get_application(stdnt.id).assign_applicant(); db.session.commit()
        actual = pos.get_plas()[0].email; expected = 'greg@wpi.edu'
        self.assertEqual(actual, expected)
    
    def test_position_get_pla(self):
        pos : Position = TestModels.soft_eng_01_position()
        stdnt : Student = TestModels.greg_jr()
        pos.get_application(stdnt.id).assign_applicant(); db.session.commit()
        actual = f"{pos.get_pla(stdnt.id)}"; expected = f"{stdnt}"
        self.assertEqual(actual, expected)
    
    def test_position_not_full_true(self):
        pos : Position = TestModels.soft_eng_01_position()
        stdnt : Student = TestModels.greg_jr()
        pos.get_application(stdnt.id).assign_applicant(); db.session.commit()
        self.assertTrue(pos.not_full())
    
    def test_position_not_full_false(self):
        pos : Position = TestModels.soft_eng_01_position()

        students = [TestModels.greg_jr(),
            TestModels.new_student('jesse', '123', 'Jesse', 'Carrelwood', 'jesse@wpi.edu', 415926535, 3.5),
            TestModels.new_student('marah', '123', 'Marah', 'Mira', 'marah@wpi.edu', 592653589, 3.5),
            TestModels.new_student('omar', '123', 'Omar', 'Greene', 'omar@wpi.edu', 265358979, 3.5),
            TestModels.new_student('alice', '123', 'Alice', 'Nguyen', 'alice@wpi.edu', 535897932, 3.5) ]
        for stdnt in students:
            if stdnt.username == 'greg':
                pos.get_application(stdnt.id).assign_applicant(); db.session.commit()
                continue
            new_app = TestModels.make_new_application(stdnt, pos, 'A', 'Sally Jones', 'A24', False, '')
            db.session.add(new_app); stdnt.applications.add(new_app)
            db.session.commit()
            pos.get_application(stdnt.id).assign_applicant(); db.session.commit()

        self.assertFalse(pos.not_full())
    
    def test_application_get_section_info(self):
        app : Application = TestModels.soft_eng_01_greg_jr_application()
        actual = f"{app.get_section_info()}"; expected = 'CS 3431 - 01 Databases'
        self.assertEqual(actual, expected)
    
    def test_application_get_section_term_et_prev_term(self):
        app : Application = TestModels.soft_eng_01_greg_jr_application()
        actual = f"{app.get_section_term()}"; expected = 'C26'
        self.assertEqual(actual, expected)
        actual = f"{app.get_prev_term()}"; expected = 'C26'
        self.assertEqual(actual, expected)
    
    def test_application_deny_applicant(self):
        app : Application = TestModels.soft_eng_01_greg_jr_application()
        app.deny_applicant()
        actual = f"{app.status}"; expected = 'Denied'
        self.assertEqual(actual, expected)
    
    def test_application_applicant_status_check(self):
        app : Application = TestModels.soft_eng_01_greg_jr_application()
        app.deny_applicant()
        self.assertTrue(app.applicant_denied()); self.assertFalse(app.applicant_assigned())
        app.assign_applicant()
        self.assertTrue(app.applicant_assigned()); self.assertFalse(app.applicant_denied())

if __name__ == '__main__':
    unittest.main(verbosity=2)