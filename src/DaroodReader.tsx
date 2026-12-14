/// <reference types="vite/client" />
import {useRef, useState} from 'react';
import {ChevronRight, Flower2, Minus, Plus, X} from 'lucide-react';
import './darood.css';

const pages = [
  {width:501, height:795},
  {width:395, height:640},
  {width:505, height:794},
  {width:496, height:803},
  {width:762, height:477},
];

export function DaroodReader({onOpen}: {onOpen: () => void}) {
  const dialog = useRef<HTMLDialogElement>(null);
  const [open, setOpen] = useState(false);
  const [english, setEnglish] = useState(false);
  const [zoom, setZoom] = useState(100);

  function start() {
    onOpen();
    setEnglish(false);
    setZoom(100);
    setOpen(true);
    dialog.current?.showModal();
  }

  return <>
    <button className="darood-link" aria-haspopup="dialog" onClick={start}>
      <Flower2 size={23}/>
      <span><small>Darood Sharif</small>Darood Taj</span>
      <ChevronRight size={18}/>
    </button>
    <dialog ref={dialog} className="darood" aria-labelledby="darood-title" onClose={()=>setOpen(false)}>
      <div className="darood-heading">
        <div><small>Darood Sharif</small><strong id="darood-title">Darood Taj</strong></div>
        <button aria-label="Close Darood Taj" onClick={()=>dialog.current?.close()}><X size={20}/></button>
      </div>
      <div className="darood-tools">
        <button aria-pressed={!english} onClick={()=>setEnglish(false)}>Arabic + Urdu</button>
        <button aria-pressed={english} onClick={()=>setEnglish(true)}>English</button>
        <button aria-label="Zoom out" disabled={zoom===100} onClick={()=>setZoom(zoom-25)}><Minus size={17}/></button>
        <button aria-label="Zoom in" disabled={zoom===250} onClick={()=>setZoom(zoom+25)}><Plus size={17}/></button>
      </div>
      {open && <div key={String(english)} className="darood-pages" tabIndex={0}
        role="region" aria-label={english?'English translation':'Arabic with Urdu translation'}
        dir={english?'ltr':'rtl'}>
        {pages.map(({width,height}, i) => {
          const translation = i===pages.length-1;
          if (translation!==english) return null;
          return <img key={i} width={width} height={height}
            style={{width:zoom+'%', maxWidth:(english?8:5.5)*zoom}}
            src={import.meta.env.BASE_URL+'darood/taj/page-'+String(i).padStart(3,'0')+'.jpg'}
            alt={english?'Darood Taj English translation':`Darood Taj with Urdu translation, page ${i+1} of 4`}/>;
        })}
      </div>}
    </dialog>
  </>;
}
