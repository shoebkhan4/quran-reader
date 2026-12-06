import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {versesForTranslationUnit} from '../src/translation-sources.ts';

const surah = JSON.parse(await readFile(new URL('../data/ale-imran.translation.review.json', import.meta.url)));
const para = JSON.parse(await readFile(new URL('../data/para-4.translation.review.json', import.meta.url)));
const result = new Map([
  ...versesForTranslationUnit('3', surah.verses),
  ...versesForTranslationUnit('para-4', para.verses),
].map(verse => [verse.id, verse]));

assert.equal(result.get('3:149').roman_urdu, surah.verses[148].roman_urdu);
assert.match(result.get('3:149').roman_urdu, /lauta denge/);
assert.equal(result.get('4:1').id, '4:1');
