Feature: Student Management
  Scenario: Add a student to the database
    Given the valid student details name "Ali" standard "8th"
    When the student details are added in the table
    Then the "Ali" student should exist in the database

  Scenario Outline: Add a group of students to the database
    Given the valid student details name "<name>" standard "<standard>"
    When the student details are added in the table
    Then the "<name>" student should exist in the database

    Examples:
    |name |standard|
    |Shyam|9th     |
    |Krishna|7th   |
    |Ram    |8th   |

  Scenario: Delete student data based on the standard
    Given the valid standard details such as "8th"
    When the given standard deleted from the table
    Then the table should not consist the "8th" standard

  Scenario Outline: Update the student data based on the class
    Given the valid standard detail such as "<given_standard>"
    When the given standard available update it to required standard "<req_standard>"
    Then the given standard "<given_standard>" should not be available in table

    Examples:
      |given_standard|req_standard|
      |9th|10th|
      |8th|9th|
      |7th|8th|