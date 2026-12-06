from django.test import SimpleTestCase
from individual.search_utils import build_search_q, MAX_SEARCH_LEN


class BuildSearchQTests(SimpleTestCase):
    def test_empty_or_whitespace_returns_empty_q(self):
        self.assertEqual(len(build_search_q("", ["first_name"]).children), 0)
        self.assertEqual(len(build_search_q("   ", ["first_name"]).children), 0)
        self.assertEqual(len(build_search_q(None, ["first_name"]).children), 0)

    def test_single_token_with_fields_and_json_fields(self):
        q = build_search_q(
            "joao",
            fields=["first_name", "last_name"],
            json_fields={"json_ext": ["nome", "vulgo"]},
        )
        text = str(q)
        self.assertIn("first_name__icontains", text)
        self.assertIn("last_name__icontains", text)
        self.assertIn("json_ext__nome__icontains", text)
        self.assertIn("json_ext__vulgo__icontains", text)

    def test_multiple_tokens_and_special_chars(self):
        q = build_search_q('Maria "Silva" 100%_test', fields=["first_name"])
        text = str(q)
        self.assertIn("Maria", text)
        self.assertIn('"Silva"', text)
        self.assertIn("100%_test", text)

    def test_truncates_over_max_length(self):
        long_term = "a" * (MAX_SEARCH_LEN + 50)
        q = build_search_q(long_term, fields=["first_name"])
        self.assertIn("a" * MAX_SEARCH_LEN, str(q))
        self.assertNotIn("a" * (MAX_SEARCH_LEN + 1), str(q))
