// Surahs 1–3 have their own reviewed files. Para 4 also contains an older
// overlapping copy of Surah 3, which must never replace those entries.
export function versesForTranslationUnit<T extends {id: string}>(unit: string, verses: T[]): T[] {
  return unit.startsWith('para-')
    ? verses.filter(verse => Number(verse.id.split(':')[0]) > 3)
    : verses;
}
