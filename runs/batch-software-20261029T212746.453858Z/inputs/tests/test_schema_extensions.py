"""Contract features required by the newly integrated scenario packages."""
import unittest

from runtime.schema import check_schema, validate
from runtime.types import ConstructionError


class SchemaExtensionsTests(unittest.TestCase):
    def test_nullable_optional_address_keeps_format_and_length_constraints(self):
        schema = {"type": ["string", "null"], "format": "email", "maxLength": 32}
        check_schema(schema)
        for value in (None, "customer@example.test"):
            self.assertEqual(validate(value, schema), [])
        for value in ("invalid", "a@b", True, "x" * 40 + "@example.test"):
            self.assertTrue(validate(value, schema))

    def test_nullable_object_anyof_validates_required_receipt_fields(self):
        schema = {"anyOf": [{"type": "null"}, {"type": "object",
                  "properties": {"id": {"type": "string", "minLength": 1}},
                  "required": ["id"], "additionalProperties": False}]}
        check_schema(schema)
        for value in (None, {"id": "receipt-1"}):
            self.assertEqual(validate(value, schema), [])
        for value in ({}, {"id": ""}, {"id": "receipt-1", "extra": 1}, []):
            self.assertTrue(validate(value, schema))

    def test_document_array_rejects_duplicates_and_bounds_not_order(self):
        schema = {"type": "array", "items": {"type": "string"},
                  "minItems": 2, "maxItems": 2, "uniqueItems": True}
        check_schema(schema)
        self.assertEqual(validate(["invoice", "chat"], schema), [])
        self.assertEqual(validate(["chat", "invoice"], schema), [])
        for value in ([], ["invoice"], ["invoice", "invoice"],
                      ["invoice", "chat", "extra"], ["invoice", None]):
            self.assertTrue(validate(value, schema))

    def test_nested_unique_objects_ignore_dictionary_key_order(self):
        obj = {"type": "object", "properties": {"a": {"type": "integer"},
               "b": {"type": "integer"}}, "required": ["a", "b"]}
        schema = {"type": "array", "items": obj, "uniqueItems": True}
        self.assertTrue(validate([{"a": 1, "b": 2}, {"b": 2, "a": 1}], schema, setup=True))

    def test_unsupported_or_ambiguous_contracts_fail_at_setup(self):
        bad = [{"type": "string", "pattern": "x"}, {"type": ["null", "null"]},
               {"type": "string", "minLength": True}, {"type": "array", "items": {"type": "string"}, "uniqueItems": 1},
               {"type": "integer", "minimum": float("inf")}, {"type": "string", "format": "uri"},
               {"type": "string", "minLength": 3, "maxLength": 1},
               {"type": "object", "required": ["missing"]},
               {"type": "string", "minItems": 1}, {"anyOf": []},
               {"anyOf": [{"type": "string"}], "maxLength": 2}]
        for schema in bad:
            with self.subTest(schema=schema), self.assertRaises(ConstructionError):
                check_schema(schema)


if __name__ == "__main__":
    unittest.main()
