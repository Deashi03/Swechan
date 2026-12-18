/** 1.19 (B7 A): a first-time tip over the exercise (tour/tips.ts). Any tap closes it for good. */
import { useSyncExternalStore } from 'react';
import { fx } from '../../feedback/fx';
import type { Tip } from '../../tour/tips';
import { getTour, markTipSeen, subscribeTour, tipDue } from '../../tour/tourState';
import { Avatar } from '../avatar/Avatar';
import { Ja } from '../components/Ja';

export function FirstTip({ tip }: { tip: Tip | null }) {
  useSyncExternalStore(subscribeTour, getTour);
  if (!tip || !tipDue(tip.key)) return null;
  const close = () => { fx.tap(); void markTipSeen(tip.key); };
  return (
    <div className="tour tour-tip" role="dialog" aria-modal="true" aria-label="Tips" onClick={close}>
      <div className="tour-bubble">
        <div className="row" style={{ gap: 10, alignItems: 'flex-end' }}>
          <span className="tour-avatar"><Avatar name={tip.avatar} size={76} always label="Jonathan ger ett tips" /></span>
          <div className="grow stack-sm tour-text">
            <p className="tour-sv" lang="sv">{tip.sv}</p>
            <Ja as="p" className="tour-ja small muted" text={tip.ja} />
          </div>
        </div>
        <div className="row tour-foot"><span className="grow xsmall muted">Tryck var som helst för att fortsätta</span><button className="btn small">Okej</button></div>
      </div>
    </div>
  );
}
