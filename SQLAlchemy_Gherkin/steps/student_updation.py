from pytest_bdd import scenario, given, when, then, parsers
from student_model import session, Student

@scenario("../features/student.feature", "Update the student data based on the class")
def test_update_students_data():
    pass

@given(parsers.parse('the valid standard detail such as "{given_standard}"'))
def standard_details(context, given_standard):
    standard_query = session.query(Student).filter_by(standard=given_standard)
    context["standard"] = standard_query

@when(parsers.parse('the given standard available update it to required standard "{req_standard}"'))
def update_the_standard(context, req_standard):
    given_standard = context["standard"]
    if given_standard.first():
        given_standard.update({Student.standard:req_standard})
        session.commit()

@then(parsers.parse('the given standard "{given_standard}" should not be available in table'))
def check_availability(context, given_standard):
    standard = session.query(Student).filter_by(standard=given_standard).first()
    print(standard)
    assert standard is None
