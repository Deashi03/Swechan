import { useEffect, useState } from 'react';
import { fx } from '../../feedback/fx';
import { useToday } from '../app/hooks';
import { markGreeted } from '../avatar/greeting';
import { getContent } from '../../content/repository';
import { checkTypedAnswer } from '../../learning/answerCheck';
import { scorePlacement } from '../../learning/placement';
import { setMeta } from '../../storage/db';
import { APP_VERSION } from '../../config/appConfig';
import { navigate } from '../app/router';
import { FrameFoot, SessionFrame } from '../session/SessionFrame';
import { Avatar } from '../avatar/Avatar';
import { Ja } from '../components/Ja';
import type { PlacementResult } from '../../storage/types';
import { isChristmasEve, isGiftPreview } from '../../config/gift';
import { GiftScreen } from '../gift/GiftScreen';

/** 1.17: the first start greets with the welcome screen, so no daily greeting comes right after it. */
function useNoGreetingToday() {
  const today = useToday();
  useEffect(() => { if (today) markGreeted(today); }, [today]);
}

export function PlacementScreen() {
  useNoGreetingToday();
  const items = getContent().placementItems;
  const [index, setIndex] = useState(-1);
  const [correct, setCorrect] = useState<Set<string>>(new Set());
  const [value, setValue] = useState('');
  const [result, setResult] = useState<PlacementResult | null>(null);

  const finishTest = async (c: Set<string>) => {
    const r = scorePlacement(items, c, Date.now());
    await setMeta('placement', r);
    await setMeta('onboarded', true);
    setResult(r);
  };
  const answer = async (ok: boolean) => {
    const it = items[index]!;
    const c = new Set(correct);
    if (ok) c.add(it.id);
    setCorrect(c);
    setValue('');
    if (index + 1 >= items.length) await finishTest(c);
    else setIndex(index + 1);
  };
  const skip = async () => {
    await setMeta('placement', { takenAt: Date.now(), skipped: true, estimatedLevel: null, perLevel: {} } satisfies PlacementResult);
    await setMeta('onboarded', true);
    navigate({ name: 'home' }, { replace: true });
  };

  if (result) {
    return (
      <div className="stack celebrate">
        <Avatar name="jonathan-stolt" size={140} label="Jonathan är stolt" />
        <h1>Tack!</h1>
        <p>{result.estimatedLevel ? <>Ditt ordförråd verkar ligga ungefär på nivå <strong>{result.estimatedLevel}</strong>.</> : 'Vi börjar från grunden.'}</p>
        <p className="small muted">Det här är en grov uppskattning från ett kort test – inte en officiell eller validerad CEFR-bedömning. Den används för att föreslå moduler, anpassa samtalsprompten och korta ner introduktionen av mycket enkla ord. Du kan göra om testet i inställningarna.</p>
        <button className="btn block" onClick={() => navigate({ name: 'home' }, { replace: true })}>Till Swechan</button>
      </div>
    );
  }
  if (index < 0) {
    return (
      <div className="stack">
        <h1>Kort nivåtest</h1>
        <p>{items.length} snabba frågor om ordförråd, stavning och böjning på olika nivåer. Det tar ungefär 3 minuter. Gissa inte – välj ”Vet inte” om du inte vet.</p>
        <Ja as="p" className="muted small" text="{語彙|ごい}・つづり・{語形変化|ごけいへんか}の{短|みじか}いテストです（{約|やく}3{分|ぷん}）。わからないときは「Vet inte」を{押|お}してください。" />
        <button className="btn block" onClick={() => setIndex(0)}>Starta testet</button>
        <button className="btn ghost block" onClick={skip}>Hoppa över</button>
      </div>
    );
  }
  const it = items[index]!;
  // 1.0: the placement test uses the same frame as the exercises (no sounds or combo: it is a test).
  return (
    <SessionFrame onExit={skip} exitLabel="Avbryt testet" menu={false} progress={index / items.length} stepKey={index}>
      {it.kind === 'meaning' ? (
        <div className="exercise">
          <div className="ex-instruction"><h2 className="ex-instruction-sv">Vad betyder ordet?</h2></div>
          <div className="ex-prompt"><div className="prompt-word" lang="sv">{it.promptSv}</div></div>
          <div className="options">
            {(it.options ?? []).map((o, i) => <button key={o} className="option" style={{ '--i': i } as React.CSSProperties} onClick={() => answer(o === it.answers[0])}><Ja text={o} /></button>)}
          </div>
        </div>
      ) : (
        <form id="placement-form" className="exercise" onSubmit={(e) => { e.preventDefault(); if (value.trim()) answer(checkTypedAnswer(value, it.answers).correct); }}>
          <div className="ex-instruction"><h2 className="ex-instruction-sv">{it.kind === 'spelling' ? it.promptSv : 'Skriv rätt form.'}</h2></div>
          <div className="ex-prompt">{it.promptJa ? <Ja text={it.promptJa} className="prompt-ja" /> : <strong lang="sv">{it.promptSv}</strong>}</div>
          <input className="input" value={value} onChange={(e) => setValue(e.target.value)} lang="sv" autoCapitalize="off" autoCorrect="off" autoComplete="off" spellCheck={false} autoFocus aria-label="Ditt svar" />
        </form>
      )}
      <FrameFoot>
        <div className="row">
          <button className="btn ghost" onClick={() => answer(false)}>Vet inte</button>
          {it.kind !== 'meaning' && <button className="btn grow" type="submit" form="placement-form" disabled={!value.trim()}>Nästa</button>}
        </div>
      </FrameFoot>
    </SessionFrame>
  );
}

/**
 * 1.17 (del 2): the daily greeting. Jonathan welcomes Urara with his welcome animation, the first time the app is
 * opened after 03:00 (avatar/greeting.ts). One button leads to the home screen, where the day's routine is.
 */
export function GreetingScreen() {
  useNoGreetingToday();
  const hour = new Date().getHours();
  const hello = hour < 10 ? 'God morgon' : hour < 18 ? 'Hej' : 'God kväll';
  // 1.18 (L9): three notes, rising in the morning and falling in the evening.
  useEffect(() => { const t = setTimeout(() => fx.greeting(hour >= 18), 300); return () => clearTimeout(t); }, []); // eslint-disable-line react-hooks/exhaustive-deps
  const helloJa = hour < 10 ? 'おはよう' : hour < 18 ? 'こんにちは' : 'こんばんは';
  return (
    <div className="stack celebrate greeting">
      <Avatar name="jonathan-valkommen" size={184} className="avatar-welcome" label="Jonathan vinkar och säger hej" />
      <h1>{hello}, Urara!</h1>
      <Ja as="p" text={`${helloJa}！{今日|きょう}もSwechanへようこそ。`} />
      <p className="muted">Välkommen till Swechan. Dagens repetition och dagens modul väntar på startsidan.</p>
      <button className="btn block" onClick={() => navigate({ name: 'home' }, { replace: true })}>Till dagens pass</button>
    </div>
  );
}

export function WelcomeScreen() {
  useNoGreetingToday();
  // 1.19 (julklappen): on Christmas Eve the first screen is a present instead, and no placement test.
  if (isGiftPreview()) return <GiftScreen preview />;
  if (isChristmasEve()) return <GiftScreen />;
  return (
    <div className="stack celebrate">
      <Avatar name="jonathan-valkommen" size={184} className="avatar-welcome" label="Jonathan vinkar och säger hej" />
      <h1>Välkommen till Swechan, Urara!</h1>
      <Ja as="p" text="Swechan へようこそ！{毎日|まいにち}{少|すこ}しずつ、スウェーデン{語|ご}の{言葉|ことば}を{増|ふ}やしていきましょう。" />
      <p className="muted">Varje dag: repetera tidigare ord och lär dig tio nya ord (fem i Grundsvenska).</p>
      <span className="badge">Version {APP_VERSION}</span>
      <button className="btn block" onClick={() => navigate({ name: 'placement' }, { replace: true })}>Gör ett kort nivåtest</button>
      <button className="btn ghost block" onClick={async () => {
        await setMeta('placement', { takenAt: Date.now(), skipped: true, estimatedLevel: null, perLevel: {} });
        await setMeta('onboarded', true);
        navigate({ name: 'home' }, { replace: true });
      }}>Hoppa över</button>
    </div>
  );
}
