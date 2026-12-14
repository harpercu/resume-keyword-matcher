import unittest
from matcher import analyze, extract_skills

class MatcherTests(unittest.TestCase):
    def test_partial_match(self):
        result = analyze("Python SQL", "Python SQL Docker")
        self.assertEqual(result["score"], 66.7)
        self.assertEqual(result["missing"], ["Docker"])

    def test_case_and_boundaries(self):
        self.assertEqual(extract_skills("python JavaScript C++"), {"Python", "JavaScript", "C++"})

    def test_no_keywords(self):
        self.assertIsNone(analyze("Python", "Friendly workplace")["score"])

    def test_duplicates(self):
        self.assertEqual(analyze("SQL", "SQL SQL")["score"], 100)

if __name__ == "__main__":
    unittest.main()
