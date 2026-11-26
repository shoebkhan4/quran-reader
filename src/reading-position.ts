export type AyatPosition={id:string;top:number;bottom:number};
/** Choose the ayat under the reader header before considering nearby headers. */
export function findReadingAyah(positions:AyatPosition[],line:number):string|null{
  const containing=positions.find(p=>p.top<=line&&p.bottom>line);
  if(containing)return containing.id;
  const nearest=positions.reduce<AyatPosition|null>((a,b)=>!a||Math.abs(b.top-line)<Math.abs(a.top-line)?b:a,null);
  return nearest?.id??null;
}
