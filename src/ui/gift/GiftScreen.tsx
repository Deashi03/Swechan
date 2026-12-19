/**
 * 1.19 (julklappen, B2 A): the first screen is a Christmas present. A wrapped parcel under falling snow; a tap
 * loosens the ribbon and lifts the lid, and the picture comes out with the greeting. "Öppna din julklapp" ends the
 * first start (no placement test, the product owner's decision) and starts the guided tour. Shown on Christmas Eve
 * only (config/gift.ts), or as a preview from the developer tools.
 */
import { useEffect, useState } from 'react';
import { fx } from '../../feedback/fx';
import { giftConfig, previewGift } from '../../config/gift';
import { tourOffForScripts } from '../../config/intro';
import { setMeta } from '../../storage/db';
import { startTour } from '../../tour/tourState';
import { navigate } from '../app/router';
import { Avatar, avatarUrl } from '../avatar/Avatar';
import { Ja } from '../components/Ja';

/** Deterministic snow: 28 flakes spread over the screen. */
const FLAKES = Array.from({ length: 28 }, (_, i) => ({
  left: (i * 37) % 100, size: 4 + ((i * 7) % 6), delay: -((i * 0.73) % 9), dur: 7 + ((i * 1.3) % 6), drift: ((i % 5) - 2) * 10,
}));

export function Snow() {
  return (
    <div className="gift-snow" aria-hidden>
      {FLAKES.map((f, i) => (
        <span key={i} style={{ left: `${f.left}%`, width: f.size, height: f.size, animationDelay: `${f.delay}s`, animationDuration: `${f.dur}s`, '--drift': `${f.drift}px` } as React.CSSProperties} />
      ))}
    </div>
  );
}

function Parcel({ open }: { open: boolean }) {
  return (
    <svg className={`gift-parcel ${open ? 'open' : ''}`} viewBox="0 0 220 220" width="220" height="220" aria-hidden>
      <ellipse cx="110" cy="206" rx="80" ry="8" fill="rgba(10,18,40,0.15)" />
      <g className="gift-box">
        <rect x="38" y="96" width="144" height="108" rx="8" fill="#d64545" stroke="#2b2a33" strokeWidth="3" />
        <rect x="98" y="96" width="24" height="108" fill="#f2c14e" stroke="#2b2a33" strokeWidth="3" />
      </g>
      <g className="gift-lid">
        <rect x="28" y="72" width="164" height="30" rx="7" fill="#e45a5a" stroke="#2b2a33" strokeWidth="3" />
        <rect x="98" y="72" width="24" height="30" fill="#f2c14e" stroke="#2b2a33" strokeWidth="3" />
        <g className="gift-bow">
          <path d="M110 72 C 80 30, 52 52, 74 70 C 84 76, 100 74, 110 72 Z" fill="#f2c14e" stroke="#2b2a33" strokeWidth="3" strokeLinejoin="round" />
          <path d="M110 72 C 140 30, 168 52, 146 70 C 136 76, 120 74, 110 72 Z" fill="#f2c14e" stroke="#2b2a33" strokeWidth="3" strokeLinejoin="round" />
          <circle cx="110" cy="70" r="9" fill="#efb43a" stroke="#2b2a33" strokeWidth="3" />
        </g>
      </g>
    </svg>
  );
}

/** `preview`: opened from the developer tools – the progress, the onboarding and the placement are left alone. */
export function GiftScreen({ preview = false }: { preview?: boolean }) {
  const [stage, setStage] = useState<'wrapped' | 'opening' | 'card'>('wrapped');

  // The animation is fetched while the parcel waits, so it plays at once when the lid comes off.
  useEffect(() => { const im = new Image(); im.src = avatarUrl(giftConfig.avatar); }, []);

  const open = () => {
    if (stage !== 'wrapped') return;
    fx.reveal();
    setStage('opening');
    setTimeout(() => setStage('card'), 1100);
  };
  const begin = async () => {
    fx.tap();
    if (preview) {
      previewGift(false);
      if (!tourOffForScripts()) await startTour();
      navigate({ name: 'home' }, { replace: true });
      return;
    }
    await setMeta('placement', { takenAt: Date.now(), skipped: true, estimatedLevel: null, perLevel: {} });
    await setMeta('onboarded', true);
    if (!tourOffForScripts()) await startTour();
    navigate({ name: 'home' }, { replace: true });
  };

  if (stage !== 'card') {
    return (
      <div className="gift" data-stage={stage}>
        <Snow />
        <div className="gift-top stack-sm">
          <h1 className="gift-title">En julklapp till dig, Urara</h1>
          <Ja as="p" text="ウララへのクリスマスプレゼント" />
        </div>
        <button type="button" className="gift-open" onClick={open} aria-label="Öppna paketet">
          <Parcel open={stage === 'opening'} />
        </button>
        <p className="gift-hint small muted">{stage === 'wrapped' ? 'Tryck på paketet' : ''}</p>
      </div>
    );
  }

  return (
    <div className="gift" data-stage="card">
      <Snow />
      <div className="gift-card stack-sm">
        <div className="gift-photo">
          <Avatar name={giftConfig.avatar} size={250} always label="Jonathan ger Urara en julklapp" />
        </div>
        {/* 1.20.2 (beslut B3 i introduktionsplanen): only the wish here – the letter is said once, in the tutorial module. */}
        <h1 className="gift-title">God jul, Urara!</h1>
        <Ja as="p" className="gift-greeting-ja" text="メリークリスマス、ウララ！" />
        <button className="btn block" onClick={begin}>Öppna din julklapp: Swechan</button>
      </div>
    </div>
  );
}
