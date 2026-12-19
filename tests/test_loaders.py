import unittest

from rag.loaders import load_json_documents, load_uploaded_documents


class FakeUpload:
    def __init__(self, name, content):
        self.name = name
        self._content = content

    def getvalue(self):
        return self._content


class LoaderTests(unittest.TestCase):
    def test_load_txt_document(self):
        documents, errors = load_uploaded_documents(
            [FakeUpload("notes.txt", b"Hello RAG")]
        )
        self.assertEqual(errors, [])
        self.assertEqual(len(documents), 1)
        self.assertEqual(documents[0].page_content, "Hello RAG")
        self.assertEqual(documents[0].metadata["file_type"], "TXT")

    def test_load_json_records(self):
        documents = load_json_documents(
            FakeUpload("data.json", b'[{"name": "Ada"}, "Hello"]')
        )
        self.assertEqual(len(documents), 2)
        self.assertEqual(documents[1].metadata["record"], 2)

    def test_empty_txt_is_reported(self):
        documents, errors = load_uploaded_documents(
            [FakeUpload("empty.txt", b"  ")]
        )
        self.assertEqual(documents, [])
        self.assertIn("empty.txt", errors[0])

    def test_unsupported_file_is_reported(self):
        documents, errors = load_uploaded_documents(
            [FakeUpload("image.png", b"binary")]
        )
        self.assertEqual(documents, [])
        self.assertIn("unsupported", errors[0])


if __name__ == "__main__":
    unittest.main()
