import unittest

from langchain_core.documents import Document

from rag.pipeline import build_rag_chain


class PipelineTests(unittest.TestCase):
    def test_empty_documents_are_rejected(self):
        with self.assertRaises(ValueError):
            build_rag_chain([])

    def test_documents_with_no_text_are_rejected(self):
        with self.assertRaises(ValueError):
            build_rag_chain([Document(page_content="   ")])


if __name__ == "__main__":
    unittest.main()
