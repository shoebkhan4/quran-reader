import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class BaqarahTranslationReviewTest(unittest.TestCase):
    def test_second_pass_restores_missing_words_and_ayah_boundaries(self):
        document = json.loads((ROOT / 'data/al-baqarah.translation.review.json').read_text(encoding='utf-8'))
        verses = {verse['id']: verse for verse in document['verses']}
        self.assertIn('ہماری راہ میں اٹھائیں', verses['2:3']['urdu'])
        self.assertNotIn('اس بستی میں جاؤ', verses['2:57']['urdu'])
        self.assertIn('اس بستی میں جاؤ', verses['2:58']['urdu'])
        self.assertNotIn('is basti mein jao', verses['2:57']['roman_urdu'])
        self.assertIn('is basti mein jao', verses['2:58']['roman_urdu'])
        self.assertIn('rangat dahdahati', verses['2:69']['roman_urdu'])
        self.assertTrue(verses['2:285']['urdu'].startswith('رسول ایمان لایا'))
        self.assertTrue(verses['2:285']['roman_urdu'].startswith('Rasool imaan laaya'))

    def test_review_sample_has_all_aligned_baqarah_records(self):
        document = json.loads((ROOT / 'data/al-baqarah.translation.review.json').read_text(encoding='utf-8'))
        verses = document['verses']
        self.assertEqual(document['surah'], 2)
        self.assertEqual(len(verses), 286)
        self.assertEqual([verse['id'] for verse in verses], [f'2:{ayah}' for ayah in range(1, 287)])
        self.assertTrue(all(verse['urdu'] and verse['roman_urdu'] for verse in verses))
        self.assertTrue(all(verse['review_status'] == 'source_roman_review_required' for verse in verses))
