from pytest_bdd import scenario, given, when, then, parsers
from student_model import Student, session

@scenario("../features/student.feature","Delete student data based on the standard")
def test_delete_student():
    pass

@given(parsers.parse('the valid standard details such as "{standard}"'))
def valid_standard_details(context, standard):
    standard = session.query(Student).filter_by(standard = standard)
    context['standard'] = standard

@when("the given standard deleted from the table")
def valid_standard_availability(context):
    standard = context['standard']
    if standard:
        standard.delete()
        session.commit()

@then(parsers.parse('the table should not consist the "{standard}" standard'))
def verify_the_standard_availability(standard):
    standard_result = session.query(Student).filter_by(standard = standard).first()
    assert standard_result is None