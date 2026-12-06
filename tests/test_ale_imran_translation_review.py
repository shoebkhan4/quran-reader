import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class AleImranTranslationReviewTest(unittest.TestCase):
    def test_review_sample_has_all_aligned_ale_imran_records(self):
        document = json.loads((ROOT / 'data/ale-imran.translation.review.json').read_text(encoding='utf-8'))
        verses = document['verses']
        self.assertEqual(document['surah'], 3)
        self.assertEqual(len(verses), 200)
        self.assertEqual([verse['id'] for verse in verses], [f'3:{ayah}' for ayah in range(1, 201)])
        self.assertTrue(all(verse['urdu'] and verse['roman_urdu'] for verse in verses))
        self.assertTrue(all(verse['review_status'] == 'source_roman_review_required' for verse in verses[:-1]))
        self.assertEqual(verses[-1]['review_status'], 'roman_transliteration_review_required')

    def test_roman_text_matches_ayah_after_source_row_shift(self):
        document = json.loads((ROOT / 'data/ale-imran.translation.review.json').read_text(encoding='utf-8'))
        verses = {verse['ayah']: verse['roman_urdu'].lower() for verse in document['verses']}
        for ayah, phrase in {149: 'ulte paon', 150: 'tumhara maula', 151: 'raub',
                             152: 'apna wada', 185: 'maut chakni', 186: 'aazmaish',
                             187: 'ahd liya', 199: 'sawab', 200: 'sarhad'}.items():
            with self.subTest(ayah=ayah):
                self.assertIn(phrase, verses[ayah])
        self.assertNotIn('186)', verses[186])

    def test_second_pass_corrects_boundaries_and_negation(self):
        document = json.loads((ROOT / 'data/ale-imran.translation.review.json').read_text(encoding='utf-8'))
        verses = {verse['id']: verse for verse in document['verses']}
        for field in ('urdu', 'roman_urdu'):
            needle = 'بولی' if field == 'urdu' else 'boli'
            self.assertNotIn(needle, verses['3:46'][field].lower())
            self.assertIn(needle, verses['3:47'][field].lower())
        self.assertIn('usi ki taraf pherenge', verses['3:83']['roman_urdu'])
        self.assertNotIn('usi ki taraf pherenge', verses['3:84']['roman_urdu'])
        self.assertIn('نہ بگاڑیں گے', verses['3:176']['urdu'])
        self.assertIn('na bigaadein', verses['3:176']['roman_urdu'])
