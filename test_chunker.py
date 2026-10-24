import unittest

from chunker import chunk_text


class ChunkTextTests(unittest.TestCase):
    def test_examples_from_colab_table(self):
        self.assertEqual(
            chunk_text("Ala ma kota i psa", 2), ["Ala ma", "kota i", "psa"]
        )
        self.assertEqual(chunk_text("Ala ma", 2), ["Ala ma"])
        self.assertEqual(chunk_text(" Ala ma\nkota ", 2), ["Ala ma", "kota"])
        self.assertEqual(chunk_text("", 3), [])

    def test_splits_into_chunks_of_max_words(self):
        self.assertEqual(
            chunk_text("one two three four five", 2),
            ["one two", "three four", "five"],
        )

    def test_chunk_may_contain_exactly_max_words(self):
        self.assertEqual(chunk_text("one two three four", 2), ["one two", "three four"])

    def test_normalizes_whitespace_to_single_spaces(self):
        self.assertEqual(chunk_text("  one\t two\nthree  ", 2), ["one two", "three"])

    def test_preserves_word_order_spelling_and_punctuation(self):
        self.assertEqual(
            chunk_text("Hello, WORLD! don't stop.", 2),
            ["Hello, WORLD!", "don't stop."],
        )

    def test_empty_or_whitespace_only_text_returns_empty_list(self):
        self.assertEqual(chunk_text("", 3), [])
        self.assertEqual(chunk_text(" \t\n", 3), [])

    def test_zero_or_negative_limit_raises_value_error(self):
        for max_words in (0, -1):
            with self.subTest(max_words=max_words):
                with self.assertRaises(ValueError):
                    chunk_text("one two", max_words)


if __name__ == "__main__":
    unittest.main()
