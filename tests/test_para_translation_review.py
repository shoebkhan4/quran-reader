import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXPECTED = {
    4: (132, '3:92', '4:23'), 5: (124, '4:24', '4:147'),
    6: (111, '4:148', '5:82'), 7: (148, '5:83', '6:110'),
    8: (142, '6:111', '7:87'), 9: (159, '7:88', '8:40'),
    10: (128, '8:41', '9:93'),
    11: (150, '9:94', '11:5'), 12: (170, '11:6', '12:52'),
    13: (155, '12:53', '15:1'), 14: (226, '15:2', '16:128'),
    15: (185, '17:1', '18:74'), 16: (269, '18:75', '20:135'),
    17: (190, '21:1', '22:78'), 18: (202, '23:1', '25:20'),
    19: (343, '25:21', '27:59'), 20: (166, '27:60', '29:44'),
    21: (179, '29:45', '33:30'), 22: (163, '33:31', '36:21'),
    23: (363, '36:22', '39:31'), 24: (175, '39:32', '41:46'),
    25: (246, '41:47', '45:37'), 26: (195, '46:1', '51:30'),
    27: (399, '51:31', '57:29'), 28: (137, '58:1', '66:12'),
    29: (431, '67:1', '77:50'), 30: (564, '78:1', '114:6'),
}


class ParaTranslationReviewTest(unittest.TestCase):
    def test_al_ankabut_rechecked_urdu_and_roman_words(self):
        document = json.loads((ROOT / 'data/para-21.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse for verse in document['verses']}
        self.assertIn('مگر کافر', records['29:47']['urdu'])
        self.assertIn('magar kaafir', records['29:47']['roman_urdu'])
        self.assertIn('باطل والے', records['29:48']['urdu'])
        self.assertIn('baatil waale zaroor shak', records['29:48']['roman_urdu'])
        self.assertIn('darmiyan gawah, jaanta', records['29:52']['roman_urdu'])
        self.assertIn('baatil par yaqeen', records['29:52']['roman_urdu'])

    def test_roman_boundaries_from_al_mursalat_through_at_takathur(self):
        records = {}
        for juz in (29, 30):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse for verse in document['verses']})
        for verse_id, phrase in {
            '75:15': 'jab bhi na suna jaayega', '75:16': 'quran ke saath',
            '77:32': 'jaise oonche mahal', '77:33': 'zard rang ke oont',
            '81:20': 'arsh ke huzoor', '81:21': 'hukm maana jaata hai',
            '85:6': 'kinaron par baithe', '85:7': 'khud gawah',
            '85:8': 'imaan laaye', '85:9': 'aasmanon aur zameen ki saltanat',
            '85:20': 'ghere hue', '85:21': 'sharaf wala quran',
            '85:22': 'lauh-e-mahfooz', '96:2': 'khoon ki phatak',
            '96:3': 'padho aur tumhara rab', '102:1': 'maal ki zyada talabi',
            '102:2': 'qabron ka munh', '102:3': 'jald jaan jaoge',
            '102:4': 'phir haan haan', '102:5': 'yaqeen ka jaanna',
            '102:6': 'jahannam ko dekhoge', '102:7': 'yaqini dekhna',
            '102:8': 'nematon ki pursish',
        }.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
        self.assertNotIn('khud gawah', records['85:6']['roman_urdu'].lower())
        self.assertNotIn('jab bhi na suna', records['75:16']['roman_urdu'].lower())
        self.assertNotIn('qabron ka munh', records['102:1']['roman_urdu'].lower())
        self.assertEqual(records['85:22']['review_status'], 'roman_transliteration_review_required')

    def test_roman_boundaries_from_al_qamar_to_al_jumuah(self):
        records = {}
        for juz in (27, 28):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse for verse in document['verses']})
        for verse_id, phrase in {
            '54:1': 'shaq ho gaya chaand', '54:2': 'koi nishani',
            '54:54': 'baagon aur nahr', '54:55': 'sach ki majlis',
            '56:36': 'banaya kunwaariyan', '56:37': 'apne shauhar par pyaariyan',
            '62:10': 'zameen mein phail jao', '62:11': 'koi tijarat ya khel',
        }.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
        self.assertEqual(records['54:1']['review_status'], 'roman_transliteration_review_required')
        self.assertNotIn('tijarat ya khel', records['62:10']['roman_urdu'].lower())
        self.assertNotIn('apne shauhar', records['56:36']['roman_urdu'].lower())

    def test_uploaded_para_records_are_complete_and_aligned(self):
        for juz, (count, first_id, last_id) in EXPECTED.items():
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            verses = document['verses']
            self.assertEqual(document['juz'], juz)
            self.assertEqual(len(verses), count)
            self.assertEqual(verses[0]['id'], first_id)
            self.assertEqual(verses[-1]['id'], last_id)
            self.assertEqual(len({verse['id'] for verse in verses}), count)
            self.assertTrue(all(verse['urdu'] and verse['roman_urdu'] for verse in verses))

    def test_user_verified_roman_correction_is_not_auto_romanized(self):
        document = json.loads((ROOT / 'data/para-11.translation.review.json').read_text(encoding='utf-8'))
        verse = next(verse for verse in document['verses'] if verse['id'] == '9:129')
        self.assertEqual(verse['review_status'], 'user_verified')
        self.assertIn('munh phere', verse['roman_urdu'])

    def test_an_nisa_corrected_terms_and_roman_characters(self):
        records = {}
        for juz in (4, 5, 6):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse['roman_urdu'] for verse in document['verses']})
        for verse_id, phrase in {'4:7': 'Tarka', '4:102': 'liye raho',
                                 '4:107': 'ki taraf se', '4:109': 'ki taraf se',
                                 '4:130': 'kushaaish', '4:153': 'humein Allah ko'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id])

    def test_ma_idah_roman_spelling_preserves_distinct_meaning(self):
        document = json.loads((ROOT / 'data/para-6.translation.review.json').read_text(encoding='utf-8'))
        verses = {verse['id']: verse['roman_urdu'] for verse in document['verses']}
        self.assertIn('jaan ko jila liya', verses['5:32'])
        self.assertIn('logon ko jila liya', verses['5:32'])
        self.assertIn('Aadam ke do beton', verses['5:27'])
        self.assertIn('masah karo', verses['5:6'])

    def test_an_am_roman_rows_remain_aligned_across_para_boundary(self):
        records = {}
        for juz in (7, 8):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse['roman_urdu'].lower() for verse in document['verses']})
        for verse_id, phrase in {'6:86': 'yunus aur loot', '6:87': 'baap dada',
                                 '6:88': 'allah ki hidayat', '6:110': 'dilon aur aankhon',
                                 '6:111': 'farishte utarte', '6:162': 'meri namaaz',
                                 '6:163': 'koi shareek', '6:164': 'aur rab chahun',
                                 '6:165': 'zameen mein tumhein naib'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id])

    def test_al_araf_roman_rows_are_rejoined_and_realigned(self):
        document = json.loads((ROOT / 'data/para-9.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse for verse in document['verses']}
        for verse_id, phrase in {'7:102': 'qoul ka sacha', '7:103': 'Moosa ko',
                                 '7:155': 'sattar mard', '7:156': 'hamare liye',
                                 '7:160': 'barah qabeelay', '7:161': 'is shehar',
                                 '7:204': 'Qur’an padha', '7:205': 'subah aur shaam',
                                 '7:206': 'usi ko sajda'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase.lower(), records[verse_id]['roman_urdu'].lower())
        for verse_id in ('7:205', '7:206'):
            self.assertEqual(records[verse_id]['review_status'], 'roman_transliteration_review_required')

    def test_al_anfal_roman_terms_match_urdu(self):
        document = json.loads((ROOT / 'data/para-10.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse['roman_urdu'] for verse in document['verses']}
        for verse_id, phrase in {'8:42': 'jo jiye daleel se jiye',
                                 '8:54': 'walon ko dubo diya',
                                 '8:64': 'tumhare pairo hue',
                                 '8:71': 'Allah jaanne wala'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id])

    def test_at_tawbah_roman_alignment_and_user_correction(self):
        records = {}
        for juz in (10, 11):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse for verse in document['verses']})
        for verse_id, phrase in {'9:1': 'bezaari ka hukm', '9:2': 'chaar mahine',
                                 '9:93': 'moakhza', '9:94': 'bahane banayenge',
                                 '9:128': 'tashreef laaye', '9:129': 'munh phere'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
        self.assertEqual(records['9:1']['review_status'], 'roman_transliteration_review_required')
        self.assertEqual(records['9:129']['review_status'], 'user_verified')

    def test_yunus_and_hud_spelling_corrections(self):
        records = {}
        for juz in (11, 12):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse['roman_urdu'] for verse in document['verses']})
        for verse_id, phrase in {'10:23': 'na-haq ziyaadati', '10:71': 'shaaq guzra',
                                 '11:17': 'peshwa aur rehmat', '11:69': 'bachhra bhuna',
                                 '11:119': 'jinnon aur aadmiyon'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id])

    def test_yusuf_roman_rows_at_split_and_para_boundary(self):
        records = {}
        for juz in (12, 13):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse for verse in document['verses']})
        for verse_id, phrase in {'12:39': 'ek allah', '12:40': 'nare naam',
                                 '12:52': 'khiyanat na ki', '12:53': 'apne nafs',
                                 '12:110': 'rasoolon ko', '12:111': 'aqlmandon'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
        self.assertEqual(records['12:111']['review_status'], 'roman_transliteration_review_required')

    def test_ar_rad_roman_spelling(self):
        document = json.loads((ROOT / 'data/para-13.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse['roman_urdu'] for verse in document['verses']}
        self.assertIn('ba-hukm-e-Khuda', records['13:11'])
        self.assertIn('garaj use', records['13:13'])

    def test_ibrahim_roman_shift(self):
        document = json.loads((ROOT / 'data/para-13.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse for verse in document['verses']}
        for verse_id, phrase in {'14:27': 'duniya ki zindagi', '14:28': 'nashukri',
                                 '14:42': 'hargiz', '14:48': 'badal di jaayegi',
                                 '14:51': 'hisaab karte', '14:52': 'hukm pahunchaana'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
        self.assertEqual(records['14:52']['review_status'], 'roman_transliteration_review_required')

    def test_al_hijr_roman_shift(self):
        document = json.loads((ROOT / 'data/para-14.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse for verse in document['verses']}
        for verse_id, phrase in {'15:49': 'mere bandon', '15:50': 'dardnaak azaab',
                                 '15:51': 'ibraheem ke mehmanon', '15:98': 'sajda walon',
                                 '15:99': 'marte dam'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
        self.assertEqual(records['15:99']['review_status'], 'roman_transliteration_review_required')

    def test_an_nahl_roman_multiple_splits(self):
        document = json.loads((ROOT / 'data/para-14.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse for verse in document['verses']}
        for verse_id, phrase in {'16:20': 'khud banaye', '16:21': 'murdah hain',
                                 '16:38': 'sacha wada', '16:39': 'is liye',
                                 '16:55': 'anqareeb jaan jaoge', '16:56': 'anjaani',
                                 '16:106': 'majboor kiya jaaye', '16:125': 'pakki tadbeer',
                                 '16:126': 'saza do', '16:128': 'nekiyan karte'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
        for verse_id in ('16:126', '16:127', '16:128'):
            self.assertEqual(records[verse_id]['review_status'], 'roman_transliteration_review_required')

    def test_al_isra_and_al_kahf_realignments(self):
        records = {}
        for juz in (15, 16):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse for verse in document['verses']})
        for verse_id, phrase in {
            '17:34': 'yateem ke maal', '17:35': 'maapo to poora maapo',
            '17:51': 'koi makhlooq', '17:52': 'na rahe the magar thoda',
            '17:82': 'shifa aur rahmat', '17:96': 'bas hai gawah',
            '17:109': 'rote hue', '17:111': 'bachcha ikhtiyar na',
            '18:22': 'kisi kitabi', '18:23': 'main kal yeh kar doonga',
            '18:56': 'hansi bana li', '18:57': 'us ke Rab ki aayatein',
            '18:71': 'kashti mein sawar', '18:72': 'na thehr sakenge',
            '18:74': 'ek ladka', '18:75': 'na thehr sakenge',
            '18:109': 'samandar mere Rab ki baaton', '18:110': 'bandagi mein kisi ko shareek',
        }.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase.lower(), records[verse_id]['roman_urdu'].lower())
        for verse_id in ('17:109', '17:110', '17:111', '18:109', '18:110'):
            self.assertEqual(records[verse_id]['review_status'], 'roman_transliteration_review_required')

    def test_maryam_and_taha_roman_boundaries(self):
        document = json.loads((ROOT / 'data/para-16.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse for verse in document['verses']}
        for verse_id, phrase in {
            '19:1': 'Kaaf Haa Yaa Ain Saad', '19:2': 'Zakariya',
            '19:97': 'tumhari zubaan', '19:98': 'kitni sangatein',
            '20:75': 'darje oonche', '20:76': 'basne ke baagh',
            '20:77': 'Moosa ko wahi', '20:126': 'teri koi na',
            '20:127': 'aakhirat ka azaab', '20:128': 'kitni sangatein',
        }.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase.lower(), records[verse_id]['roman_urdu'].lower())
        self.assertEqual(records['19:1']['review_status'], 'roman_transliteration_review_required')
        self.assertNotIn('basne ke baagh', records['20:75']['roman_urdu'].lower())

    def test_al_muminun_replaces_wrong_surah_and_unreadable_roman(self):
        document = json.loads((ROOT / 'data/para-18.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse for verse in document['verses']}
        for verse_id, phrase in {
            '23:1': 'imaan wale', '23:2': 'apni namaz',
            '23:15': 'marne wale', '23:16': 'qayamat ke din',
            '23:23': 'nooh ko', '23:44': 'apne rasool',
            '23:64': 'fariyaad karne lage', '23:65': 'fariyad na karo',
            '23:76': 'azaab mein pakda', '23:91': 'koi bachcha',
            '23:118': 'rahm farma',
        }.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
        for verse_id in ('23:1', '23:16', '23:64', '23:76', '23:118'):
            self.assertEqual(records[verse_id]['review_status'], 'roman_transliteration_review_required')

    def test_reviewed_boundaries_and_terms_through_ar_rum(self):
        records = {}
        for juz in (18, 19, 20, 21):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse for verse in document['verses']})
        for verse_id, phrase in {
            '24:9': 'agar mard sachha ho', '24:10': 'tumhara parda khol deta',
            '24:11': 'bada buhtan', '24:20': 'is ka maza chakhte',
            '24:21': 'shaitaan ke qadamoon', '25:44': 'chaupaaye',
            '26:46': 'gire jaadugar', '26:47': 'saare jahan ka rab',
            '26:177': 'kya darte nahi', '26:227': 'kis karwat',
            '27:4': 'woh bhatak rahe hain', '27:5': 'bura azaab',
            '27:65': 'ghaib nahi jaante', '27:66': 'ilm ka silsila',
            '28:29': 'tum taapo', '28:50': 'hidaayat nahi farmaata',
            '28:82': 'ehsaan na farmaata', '29:47': 'magar kaafir',
            '30:19': 'zameen ko jilaata', '30:39': 'unheen ke doone',
            '30:60': 'subuk (be-sabr) na kar dein',
        }.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
        self.assertNotIn('mard jhoota', records['24:9']['roman_urdu'].lower())
        self.assertNotIn('fariyad', records['24:21']['roman_urdu'].lower())
        for verse_id in ('26:177', '26:227', '28:64', '28:82', '28:88'):
            self.assertEqual(records[verse_id]['review_status'], 'roman_transliteration_review_required')

    def test_reader_reported_roman_wording(self):
        document = json.loads((ROOT / 'data/para-21.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse['roman_urdu'].lower() for verse in document['verses']}
        self.assertIn('azaab unhein oopar se', records['29:55'])
        self.assertIn('paaon ke neeche se dhaanp lega', records['29:55'])
        self.assertIn('miskeen', records['30:38'])
        self.assertNotIn('maskeen', records['30:38'])
        self.assertIn('zyada lene ki niyyat se do', records['30:39'])
        self.assertIn('us din log alag alag ho jaayenge', records['30:43'])
        self.assertIn('use tukdon mein baant deta hai', records['30:48'])
        self.assertIn('jinnon aur aadmiyon', records['32:13'])

    def test_luqman_roman_readability(self):
        document = json.loads((ROOT / 'data/para-21.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse['roman_urdu'] for verse in document['verses']}
        for verse_id, phrase in {'31:6': 'behka dein', '31:17': 'iftaad',
                                 '31:23': 'dilon ki baat', '31:24': 'bebas kar',
                                 '31:33': 'nafa de'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id].lower())

    def test_saba_reader_reported_verse_uses_complete_words(self):
        document = json.loads((ROOT / 'data/para-22.translation.review.json').read_text(encoding='utf-8'))
        verse = next(row for row in document['verses'] if row['id'] == '34:45')
        self.assertIn('daswein hisse', verse['roman_urdu'].lower())
        self.assertIn('inkaar karna', verse['roman_urdu'].lower())
        self.assertIn('انکار کرنا', verse['urdu'])
        self.assertEqual(verse['review_status'], 'source_roman_review_required')

    def test_as_sajdah_rejoins_and_realigns_roman(self):
        document = json.loads((ROOT / 'data/para-21.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse['roman_urdu'] for verse in document['verses']}
        for verse_id, phrase in {'32:16': 'khwabgahon se', '32:24': 'sabr kiya',
                                 '32:25': 'tumhara rab', '32:26': 'kitni sangatein',
                                 '32:27': 'khushk zameen', '32:28': 'kab hoga',
                                 '32:29': 'kafiron ko'}.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id].lower())
        self.assertNotIn('kafiron ko', records['32:28'].lower())

    def test_roman_alignment_from_al_ahzab_through_ghafir(self):
        records = {}
        for juz in (21, 22, 23, 24):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse for verse in document['verses']})
        for verse_id, phrase in {
            '33:1': 'khauf rakhna', '33:2': 'pairwi rakho',
            '33:30': 'haya ke khilaf', '33:31': 'farmanbardar rahe',
            '33:72': 'amaanat pesh', '33:73': 'azaab de munafiq',
            '34:23': 'shafaat kaam', '34:24': 'rozi deta',
            '34:25': 'agar koi jurm', '34:53': 'kufr kar chuke',
            '34:54': 'girohon se', '35:14': 'rawa na kar sakein',
            '35:41': 'hilm wala bakhshne wala', '36:3': 'rasoolon mein se',
            '36:4': 'seedhi raah', '36:54': 'magar apne kiye',
            '37:22': 'haanko', '37:84': 'salaamat dil',
            '38:49': 'achha thikana', '38:50': 'basne ke baagh',
            '38:59': 'tang jagah', '38:60': 'tabi bole',
            '39:33': 'yehi dar wale hain', '39:34': 'un ke liye',
            '39:71': 'tumheen mein se', '40:1': 'haa meem',
            '40:54': 'aqlmandon', '40:55': 'ae mehboob',
            '40:79': 'chaupaaye',
        }.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
        self.assertEqual(records['33:1']['review_status'], 'roman_transliteration_review_required')
        self.assertEqual(records['34:54']['review_status'], 'roman_transliteration_review_required')
        self.assertNotIn('rozi deta', records['34:23']['roman_urdu'].lower())
        self.assertNotIn('tang jagah', records['38:60']['roman_urdu'].lower())

    def test_sad_unclear_passages_keep_kanzul_iman_reading(self):
        document = json.loads((ROOT / 'data/para-23.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse for verse in document['verses']}
        for verse_id, phrases in {
            '38:17': ('dawood ko yaad karo', 'rujoo karne', 'lautne'),
            '38:32': ('ghodon ki mohabbat', 'rab ki yaad ke liye', 'nazron se ojhal'),
            '38:33': ('ghodon ki pindliyon aur gardanon', 'haath pherne'),
            '38:43': ('ghar wale ata farmaye', 'un ke barabar aur bhi', 'naseehat'),
        }.items():
            with self.subTest(verse_id=verse_id):
                for phrase in phrases:
                    self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
                self.assertEqual(records[verse_id]['review_status'], 'source_roman_review_required')

    def test_roman_alignment_from_fussilat_through_qaf(self):
        records = {}
        for juz in (24, 25, 26):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse for verse in document['verses']})
        for verse_id, phrase in {
            '41:19': 'aglon ko rokenge', '41:20': 'jab wahan',
            '41:25': 'bhala kar dikhaya', '42:3': 'tum se aglon',
            '42:4': 'aasman mein', '42:12': 'kunjiyan',
            '42:13': 'nooh ko', '42:52': 'jaan-fiza',
            '42:53': 'allah ki raah', '43:79': 'pakka karne',
            '43:80': 'aahista baat', '46:19': 'zulm na hoga',
            '46:20': 'jis din kaafir', '49:1': 'aage na badho',
            '49:2': 'aawazen oonchi', '49:11': 'auratein auraton se',
            '49:12': 'gheebat na karo', '49:13': 'ek mard aur ek aurat',
            '50:1': 'qaaf', '50:17': 'do lene wale',
            '50:18': 'muhafiz taiyaar', '50:45': 'quran se naseehat',
        }.items():
            with self.subTest(verse_id=verse_id):
                self.assertIn(phrase, records[verse_id]['roman_urdu'].lower())
        for verse_id in ('42:53', '49:1', '50:1', '50:17', '50:45'):
            self.assertEqual(records[verse_id]['review_status'], 'roman_transliteration_review_required')
        self.assertNotIn('aawazen oonchi', records['49:1']['roman_urdu'].lower())
        self.assertNotIn('musalman musalman bhai', records['50:10']['roman_urdu'].lower())

    def test_second_pass_source_corrections_and_verse_boundaries(self):
        records = {}
        for juz in range(4, 15):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse for verse in document['verses']})
        for verse_id, urdu, roman in (
            ('5:12', 'رسولوں', 'Rasoolon'),
            ('5:61', 'تو کہتے ہیں', 'to kehte hain'),
            ('6:57', 'روشن دلیل', 'roshan daleel'),
            ('6:86', 'فضیلت دی', 'fazilat di'),
            ('7:4', 'رات میں آیا یا', 'raat mein aaya ya'),
            ('7:99', 'نڈر', 'nidar'),
            ('8:17', 'نہ پھینکی تھی', 'na phainki thi'),
            ('8:19', 'پھر سزا دیں گے', 'phir saza denge'),
            ('9:39', 'تمہیں سخت سزا', 'tumhein sakht saza'),
            ('9:46', 'ناپسند ہوا', 'naapasand hua'),
            ('11:66', 'قوی عزت', 'qawi izzat'),
            ('12:18', 'اللہ ہی سے مدد', 'Allah hi se madad'),
            ('15:74', 'اس کے نیچے', 'us ke neeche'),
        ):
            with self.subTest(verse_id=verse_id):
                self.assertIn(urdu, records[verse_id]['urdu'])
                self.assertIn(roman, records[verse_id]['roman_urdu'])
        for field, phrase in (('urdu', 'آنکھیں کھلی'), ('roman_urdu', 'aankhen khuli')):
            self.assertIn(phrase, records['14:42'][field])
            self.assertNotIn(phrase, records['14:43'][field])
        self.assertIn('mohlat hai', records['15:37']['roman_urdu'])
        self.assertIn('maloom waqt', records['15:38']['roman_urdu'])
        self.assertNotIn('مال سے واپس', records['4:20']['urdu'])
        self.assertNotIn('پھر ان', records['7:102']['urdu'])
        self.assertIn('فرعون', records['7:103']['urdu'])

    def test_al_isra_second_pass_restores_negation_and_missing_urdu(self):
        document = json.loads((ROOT / 'data/para-15.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse for verse in document['verses']}
        self.assertIn('اور جو ناحق مارا جائے', records['17:33']['urdu'])
        self.assertIn('jo na-haq maara jaaye', records['17:33']['roman_urdu'])
        self.assertIn('مال کے پاس نہ جاؤ', records['17:34']['urdu'])
        self.assertIn('maal ke paas na jao', records['17:34']['roman_urdu'])
        self.assertIn('جب اسے برائی پہنچے', records['17:83']['urdu'])
        self.assertEqual(records['17:94']['urdu'].count('اور کس بات نے'), 1)

    def test_al_kahf_second_pass_restores_urdu_boundaries(self):
        document = json.loads((ROOT / 'data/para-15.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse for verse in document['verses']}
        self.assertIn('کسی کتابی سے کچھ نہ پوچھو', records['18:22']['urdu'])
        self.assertIn('میں کل یہ کردوں گا', records['18:23']['urdu'])
        self.assertNotIn('کسی کتابی', records['18:23']['urdu'])
        self.assertIn('ان کی ہنسی بنالی', records['18:56']['urdu'])
        self.assertNotIn('ان کی ہنسی بنالی', records['18:57']['urdu'])
        self.assertIn('تمہارے دشمن', records['18:50']['urdu'])
        self.assertIn('tumhare dushman', records['18:50']['roman_urdu'])

    def test_maryam_second_pass_spelling_and_restored_word(self):
        document = json.loads((ROOT / 'data/para-16.translation.review.json').read_text(encoding='utf-8'))
        records = {verse['id']: verse for verse in document['verses']}
        self.assertIn('بتانے والوں میں سے', records['19:58']['urdu'])
        self.assertIn('batane walon mein se', records['19:58']['roman_urdu'])
        self.assertIn('ghutnon ke bal', records['19:68']['roman_urdu'])
        self.assertIn('ko poojta hai', records['19:42']['roman_urdu'])

    def test_second_pass_through_ar_rum_repairs_source_text(self):
        records = {}
        for juz in range(16, 22):
            document = json.loads((ROOT / f'data/para-{juz}.translation.review.json').read_text(encoding='utf-8'))
            records.update({verse['id']: verse for verse in document['verses']})
        for verse_id, urdu, roman in (
            ('20:70', 'سب جادوگر سجدے', 'sab jadoogar sajde'),
            ('20:86', 'وعدہ نہ کیا تھا', 'waada na kiya tha'),
            ('22:13', 'پوجتے ہیں', 'poojte hain'),
            ('22:35', 'سہنے والے', 'sehne wale'),
            ('23:14', 'بہتر بنانے والا', 'behtar banane wala'),
            ('23:16', 'قیامت کے دن اٹھائے', 'qayamat ke din uthaye'),
            ('26:14', 'قتل کر دیں', 'qatl kar dein'),
            ('26:46', 'گرے جادوگر', 'gire jaadugar'),
            ('27:65', 'غیب نہیں جانتے', 'ghaib nahi jaante'),
            ('28:50', 'ہدایت نہیں فرماتا', 'hidaayat nahi farmaata'),
            ('28:82', 'احسان نہ فرماتا', 'ehsaan na farmaata'),
            ('30:3', 'مغلوبی کے بعد', 'maghloobi ke baad'),
            ('30:43', 'اللہ کی طرف سے', 'Allah ki taraf se'),
        ):
            with self.subTest(verse_id=verse_id):
                self.assertIn(urdu, records[verse_id]['urdu'])
                self.assertIn(roman, records[verse_id]['roman_urdu'])
        self.assertNotIn('سبحان اللہ کیا عجیب حال', records['20:70']['urdu'])
        self.assertNotIn('(ف۹۱۲', records['22:5']['urdu'])
        self.assertIn('پھر گوشت کی بوٹی', records['22:5']['urdu'])
        self.assertIn('حق کو چھوڑے ہوئے', records['23:67']['urdu'])
        self.assertNotIn('حق کو چھوڑے ہوئے', records['23:68']['urdu'])
        self.assertNotIn('مرد جھوٹا ہے', records['24:9']['urdu'])
        self.assertIn('تمہارا پردہ کھول دیتا', records['24:10']['urdu'])
        self.assertNotIn('تمہارا پردہ کھول دیتا', records['24:11']['urdu'])
        self.assertIn('تم اس کا مزہ چکھتے', records['24:20']['urdu'])
        self.assertNotIn('تم اس کا مزہ چکھتے', records['24:21']['urdu'])
        self.assertNotIn('(ف۹۱٦', records['25:7']['urdu'])
        self.assertIn('کوئی فرشتہ', records['25:7']['urdu'])
        self.assertEqual(records['25:70']['urdu'].count('اور اچھا کام کرے'), 1)
        self.assertIn('تو وہ بھٹک رہے ہیں', records['27:4']['urdu'])
        self.assertNotIn('تو وہ بھٹک رہے ہیں', records['27:5']['urdu'])
        self.assertNotEqual(records['27:65']['urdu'], records['27:66']['urdu'])
