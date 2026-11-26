export type ReadingMode='both'|'arabic'|'translation';
export type ReadingPlace={name:string;ayah:string;view:'surah'|'para';mode:ReadingMode;language:'roman'|'urdu';updated:string};
export type ReadingContext=Pick<ReadingPlace,'view'|'mode'|'language'>;
export function updateTrackedPlace(places:(ReadingPlace|null)[],slot:number|null,ayah:string,context:ReadingContext,updated:string):(ReadingPlace|null)[]{
  if(slot===null||!Number.isInteger(slot)||slot<0||slot>=5)return places;
  const place=places[slot];
  if(!place)return places;
  if(place.ayah===ayah&&place.view===context.view&&place.mode===context.mode&&place.language===context.language)return places;
  const next=[...places];
  next[slot]={...place,...context,ayah,updated};
  return next;
}
