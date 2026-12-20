/** 1.19 (B7 A): a first-time tip over the exercise (tour/tips.ts). Any tap closes it for good. */
import { useEffect, useSyncExternalStore } from 'react';
import { createPortal } from 'react-dom';
import { fx } from '../../feedback/fx';
import type { Tip } from '../../tour/tips';
import { getTour, markTipSeen, subscribeTour, tipDue } from '../../tour/tourState';
import { Avatar } from '../avatar/Avatar';
import { Ja } from '../components/Ja';
import { introEveryStart } from '../../config/intro';

export function FirstTip({ tip }: { tip: Tip | null }) {
  useSyncExternalStore(subscribeTour, getTour);
  const shown = !!tip && tipDue(tip.key);
  // 1.20.12: no keyboard under the tip. The writing exercise takes the focus when it comes, and the keyboard then
  // covered the tip's button; she taps the field herself when the tip is gone.
  useEffect(() => {
    if (!shown) return;
    const drop = () => {
      const el = document.activeElement;
      if (el instanceof HTMLElement && el.matches('input, textarea')) el.blur();
    };
    drop();
    document.addEventListener('focusin', drop);
    return () => document.removeEventListener('focusin', drop);
  }, [shown]);
  if (!tip || !shown) return null;
  const close = () => { fx.tap(); void markTipSeen(tip.key); };
  return createPortal(
    <div className="tour tour-tip" role="dialog" aria-modal="true" aria-label="Tips" onClick={close}>
      <div className="tour-bubble">
        <div className="row tour-body">
          <span className="tour-avatar"><Avatar name={tip.avatar} size={52} always label="Jonathan ger ett tips" /></span>
          <div className="grow stack-sm tour-text">
            <Ja as="p" className="tour-main" text={tip.ja} />
            {introEveryStart() && <p className="tour-dev-sv xsmall muted" lang="sv">{tip.sv}</p>}
          </div>
        </div>
        <div className="row tour-foot"><Ja className="grow xsmall muted" text="どこでも{押|お}すと{続|つづ}きます" /><button className="btn small" lang="ja" aria-label="Okej">OK</button></div>
      </div>
    </div>,
    document.body,
  );
}
