import unittest

from app import parse_result


class ParseResultTest(unittest.TestCase):
    def test_valid(self):
        text = '{"match_score": 70, "matched_skills": [], "missing_skills": [], "suggestions": []}'
        self.assertEqual(parse_result(text)["match_score"], 70)

    def test_missing_fields(self):
        with self.assertRaises(ValueError):
            parse_result('{"match_score": 70}')


if __name__ == "__main__":
    unittest.main()
