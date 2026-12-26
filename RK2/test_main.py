import unittest

from main import (Faculty, FacultyUniversity, University, faculties_on_a,
                  minimum_budgets, faculty_university_pairs)


class TestQueries(unittest.TestCase):
    def setUp(self):
        self.universities = [
            University(1, "Северный"),
            University(2, "Южный"),
            University(3, "Западный"),
        ]
        self.faculties = [
            Faculty(10, "Физический", 900, 1),
            Faculty(20, "Авиационный", 500, 2),
            Faculty(30, "Архитектурный", 700, 1),
        ]

    def test_faculties_on_a(self):
        self.assertEqual(faculties_on_a(self.universities, self.faculties), [
            ("Авиационный", "Южный"),
            ("Архитектурный", "Северный"),
        ])

    def test_minimum_budgets_sorted_without_empty_university(self):
        self.assertEqual(minimum_budgets(self.universities, self.faculties), [
            ("Южный", 500),
            ("Северный", 700),
        ])

    def test_many_to_many_sorted_by_faculty(self):
        relations = [
            FacultyUniversity(10, 1),
            FacultyUniversity(20, 2),
            FacultyUniversity(20, 1),
        ]
        result = faculty_university_pairs(self.universities, self.faculties, relations)
        self.assertEqual(result, [
            ("Авиационный", "Южный"),
            ("Авиационный", "Северный"),
            ("Физический", "Северный"),
        ])


if __name__ == "__main__":
    unittest.main()
