/**
 * Word introduction in step 1 – one part at a time (1.0, etapp 5; beslutat 2 december).
 * The picture and the word stay at the top; the part below is replaced with Nästa, dots show how
 * many parts are left, and the button sits in the frame's foot. At most five parts:
 *   1. betydelse (Swedish definition, Japanese definition for concept words),
 *   2. exempel (the first two example sentences, read aloud when the part appears),
 *   3. förklaring (explanation and usage note, if the word has them),
 *   4. mer om ordet (forms, other senses, grammar notes and comparisons, if any).
 * For words well below the learner's level, meaning and examples share one part.
 * The word is read aloud when it appears, and the examples when their part appears – always in the
 * same task as the tap that led there, because iPhone only speaks in response to a tap.
 * "Jag kan redan det här ordet" sits in a pull-out menu at the edge, not next to Nästa (japanska appen 0.15).
 */
import { useLayoutEffect, useMemo, useState, type ReactNode } from 'react';
import { getContent } from '../../content/repository';
import { inflectionForms } from '../../content/morphology';
import { getSpeech } from '../../audio/speech';
import { fx } from '../../feedback/fx';
import { posSv } from '../../learning/exercises/generate';
import { useSettings } from '../app/hooks';
import { Ja } from '../components/Ja';
import { PronunciationButton } from '../components/Pronunciation';
import { SpeakButton } from '../components/SpeakButton';
import { ComparisonView } from '../dictionary/ComparisonView';
import { SvText } from '../components/SvText';
import { OtherSenses } from './OtherSenses';
import { PhotoCredit, WordImage } from '../components/WordImage';
import { imageFor } from '../../content/images';
import { fitWord } from '../components/fitWord';
import { EdgeDrawer } from '../session/EdgeDrawer';
import { FrameFoot } from '../session/SessionFrame';
import { getNoListen } from '../session/listening';
import { useEnterToContinue } from './AnswerBox';

type Part = { key: string; label: string; node: ReactNode; speak?: string[] };

export function WordIntro({ senseId, compact, onNext, onKnown }: { senseId: string; compact: boolean; onNext: () => void; onKnown?: () => void }) {
  const repo = getContent();
  const ref = repo.getSense(senseId);
  const settings = useSettings();
  const [step, setStep] = useState(0);

  const parts = useMemo<Part[]>(() => {
    if (!ref) return [];
    const { entry, sense } = ref;
    const forms = inflectionForms(entry.inflection);
    const notes = repo.grammarNotesFor(senseId);
    const cmp = repo.comparisonsForSense(senseId)[0];
    const examples = sense.examples.slice(0, 2);
    const meaning = (
      <div className="stack-sm">
        <p style={{ margin: 0 }}><SvText text={sense.defSv} exclude={[entry.id]} /></p>
        {(sense.concept || sense.explanation || !compact) && <Ja text={sense.defJa} as="p" className="ja-word" />}
      </div>
    );
    const exampleNode = (
      <div className="stack-sm">
        {examples.map((x, i) => (
          <div key={i} className="intro-example">
            <div className="row"><span className="grow"><SvText text={x.sv} exclude={[entry.id]} /></span><SpeakButton text={x.sv} label="Lyssna på meningen" /></div>
            <Ja text={x.ja} as="div" className="ja-word ja-example" />
          </div>
        ))}
      </div>
    );
    const out: Part[] = [];
    if (compact) out.push({ key: 'meaning', label: 'Betydelse och exempel', node: <>{meaning}{exampleNode}</>, speak: examples.map((x) => x.sv) });
    else {
      out.push({ key: 'meaning', label: 'Betydelse', node: meaning });
      out.push({ key: 'examples', label: 'Exempel', node: exampleNode, speak: examples.map((x) => x.sv) });
    }
    if (sense.explanation || sense.usageNote) out.push({
      key: 'explanation', label: 'Förklaring',
      node: (
        <div className="stack-sm">
          {sense.explanation && (
            <div className="card tint-primary small stack-sm" style={{ boxShadow: 'none' }} data-testid="word-explanation">
              <div className="xsmall muted" style={{ fontWeight: 800 }}>Förklaring · <Ja text="{詳|くわ}しい{説明|せつめい}" /></div>
              <div><SvText text={sense.explanation.sv} exclude={[entry.id]} /></div>
              <Ja text={sense.explanation.ja} as="div" className="ja-word" />
            </div>
          )}
          {sense.usageNote && (
            <div className="card tint-warning small stack-sm" style={{ boxShadow: 'none' }}>
              <div><SvText text={sense.usageNote.sv} exclude={[entry.id]} /></div>
              <Ja text={sense.usageNote.ja} as="div" className="ja-word" />
            </div>
          )}
        </div>
      ),
    });
    if (forms.length > 1 || entry.senses.length > 1 || notes.length > 0 || cmp) out.push({
      key: 'more', label: 'Mer om ordet',
      node: (
        <div className="stack-sm">
          {forms.length > 1 && <div className="small" lang="sv"><span className="xsmall muted" style={{ fontWeight: 800 }}>Böjning </span>{forms.map((f) => f.form).join(' – ')}</div>}
          <OtherSenses entry={entry} currentSenseId={senseId} />
          {notes.map((n) => (
            <div key={n.id} className="card small stack-sm">
              <Ja text={n.titleJa} as="div" className="ja-gloss" />
              <Ja text={n.bodyJa} as="p" className="ja-word" />
            </div>
          ))}
          {cmp && <ComparisonView cmp={cmp} highlight={senseId} />}
        </div>
      ),
    });
    return out;
  }, [ref, repo, senseId, compact]);

  const speakPart = (i: number, withWord: boolean) => {
    if (getNoListen() || !ref) return;
    const texts = [...(withWord ? [ref.entry.lemma] : []), ...(parts[i]?.speak ?? [])];
    if (texts.length) getSpeech().speakAll(texts, { rate: settings.ttsRate, gapMs: 1500 });
  };

  // The word is read when it appears (the tap that showed the card is still the current task).
  useLayoutEffect(() => { speakPart(0, true); return () => getSpeech().stop(); }, [senseId]); // eslint-disable-line react-hooks/exhaustive-deps

  const last = step >= parts.length - 1;
  const next = () => {
    if (last) { getSpeech().stop(); onNext(); return; }
    fx.reveal();
    setStep(step + 1);
    speakPart(step + 1, false);
  };
  useEnterToContinue(next);

  if (!ref) return <><p className="muted">Ordet kunde inte visas.</p><FrameFoot><button className="btn block" onClick={onNext}>Fortsätt</button></FrameFoot></>;
  const { entry, sense } = ref;
  const infl = entry.inflection;
  const part = parts[step];
  return (
    <div className="intro">
      <div className="intro-top">
        <span className="intro-tag">Nytt ord · <Ja text="{新|あたら}しい{言葉|ことば}" className="xsmall" /></span>
        {parts.length > 1 && (
          <span className="intro-dots" aria-label={`Del ${step + 1} av ${parts.length}`}>
            {parts.map((p, i) => <i key={p.key} className={i <= step ? 'on' : ''} />)}
          </span>
        )}
      </div>
      <div className="intro-card">
        {imageFor(senseId) && <div className="intro-picture"><WordImage senseId={senseId} size={180} label={entry.lemma} mode="intro" /><PhotoCredit senseId={senseId} /></div>}
        <div className="row">
          <div className="grow fit-box">
            <div className="prompt-word fit-word" lang="sv" {...fitWord(entry.lemma)}>{infl.kind === 'noun' && <span className="muted" style={{ fontWeight: 400 }}>{infl.gender} </span>}{entry.lemma}</div>
            <div className="small muted">{posSv(entry.pos)}{infl.kind === 'verb' && infl.particle ? ' · partikelverb' : ''}</div>
          </div>
          <SpeakButton text={entry.lemma} />
        </div>
        <Ja text={sense.ja} className="prompt-ja" as="div" />
        {entry.senses.length > 1 && sense.labelSv && <div className="xsmall muted">Betydelse {entry.senses.findIndex((x) => x.id === senseId) + 1} av {entry.senses.length}: {sense.labelSv}</div>}
        <PronunciationButton word={entry.lemma} />
      </div>
      {part && (
        <section className="intro-part card" key={part.key} aria-label={part.label}>
          <div className="xsmall muted intro-part-label">{part.label}</div>
          {part.node}
        </section>
      )}
      <FrameFoot>
        <button className="btn block" onClick={next}>{last ? 'Öva på ordet' : 'Nästa'}</button>
      </FrameFoot>
      {onKnown && (
        <EdgeDrawer label="Fler val för ordet" items={[{ key: 'known', title: 'Jag kan redan det här ordet', note: 'Hoppar över övningarna för ordet. Det repeteras som vanligt. Går att ångra.', icon: 'check', tone: 'good', onSelect: onKnown }]} />
      )}
    </div>
  );
}
