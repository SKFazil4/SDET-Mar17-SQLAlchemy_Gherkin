from pytest_bdd import scenario, given, when, then, parsers
from student_model import Student, session

@scenario('../features/student.feature', 'Add a student to the database')
def test_add_student():
    pass

@scenario('../features/student.feature', 'Add a group of students to the database')
def test_add_group_students():
    pass

@given(parsers.parse('the valid student details name "{name}" standard "{standard}"'))
def valid_student_details(context, name, standard):
    student = Student(name=name, standard=standard)
    context['student'] = student

@when("the student details are added in the table")
def add_student_details(context):
    session.add(context['student'])
    session.commit()

@then(parsers.parse('the "{name}" student should exist in the database'))
def check_student_availability(context, name):
    result = session.query(Student).filter_by(name=name).first()
    print(result.name)
    assert result is not None
    assert result.name == name
