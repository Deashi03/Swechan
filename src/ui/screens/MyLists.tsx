/**
 * 1.17 (del 3, punkt 12): Mina listor, reached from Urara's menu on the home screen. Word lists saved from the
 * dictionary ("Välj ord" → "Spara som lista") can be practised again, renamed, changed and deleted.
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useState } from 'react';
import { getContent } from '../../content/repository';
import { deleteWordList, ensureWantedList, LEARN_BATCH, moveFirstInList, sortLists, startWordPractice, updateWordList, WANTED_LIST_ID } from '../../modules/wordPractice';
import { knowledgeLevel } from '../../learning/knowledge';
import { LEVEL_SV } from '../dictionary/EntryView';
import { now } from '../../lib/clock';
import { getDb } from '../../storage/db';
import { goBack, href, navigate } from '../app/router';
import { useSensesReady } from '../app/useSenses';
import { Avatar } from '../avatar/Avatar';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { PageHeader } from '../components/PageHeader';
import { PageSkeleton } from '../components/Skeleton';
import { toast } from '../components/Toast';
import { askConfirm } from '../components/Confirm';
import { WordImage } from '../components/WordImage';
import { ListNameSheet } from '../dictionary/SelectionBar';
import { startSelecting } from '../dictionary/selection';
import { ContinuePractice } from './DictionaryScreen';

const words = (n: number) => `${n} ord`;

export async function practise(senseIds: string[], listId: string) {
  const wp = await startWordPractice(senseIds, listId);
  if (!wp) { toast('Orden i listan är borttagna ur repetitionen och kan inte övas'); return; }
  navigate({ name: 'wordPractice' });
}

export function ListsScreen() {
  // 1.21: the standing list "Ord jag vill kunna" is always first.
  useEffect(() => { ensureWantedList().catch(() => undefined); }, []);
  const lists = useLiveQuery(async () => sortLists(await getDb().wordLists.toArray()), []);
  if (!lists) return <PageSkeleton />;
  return (
    <div className="stack">
      <PageHeader title="Mina listor" onBack={() => goBack({ name: 'home' })} />
      <ContinuePractice />
      {lists.length === 0 ? (
        <div className="empty-state">
          <Avatar name="urara-tanker" size={112} label="Urara tänker" />
          <p className="muted small">Inga listor ännu. Tryck på ”Välj ord” i ordboken, välj orden och tryck ”Spara som lista”.</p>
          <button className="btn" onClick={() => { startSelecting(); navigate({ name: 'dictionary' }); }}>Välj ord i ordboken</button>
        </div>
      ) : (
        <>
          <ul className="list card" style={{ padding: '0 16px' }} aria-label="Mina listor">
            {lists.map((l) => (
              <li key={l.id} className="row" style={{ gap: 8 }}>
                <a className="list-item grow" href={href({ name: 'list', id: l.id })}>
                  <span className="icon-circle" aria-hidden><Icon name="bookmark" size={18} /></span>
                  <span className="grow"><strong>{l.name}</strong><br /><span className="xsmall muted">{words(l.senseIds.length)}{l.lastPracticedAt ? ` · senast övad ${new Date(l.lastPracticedAt).toLocaleDateString('sv-SE', { day: 'numeric', month: 'short' })}` : ''}</span></span>
                </a>
                <button className="btn small" onClick={() => void practise(l.senseIds, l.id)} aria-label={`Öva på ${l.name}`}>Öva</button>
              </li>
            ))}
          </ul>
          <button className="btn secondary block" onClick={() => { startSelecting(); navigate({ name: 'dictionary' }); }}><Icon name="plus" size={16} /> Ny lista</button>
        </>
      )}
    </div>
  );
}

/** 1.21 (förslag 15): when the word comes back in the review, in words. */
export function dueSv(due: number, at: number): string {
  const days = Math.ceil((due - at) / 86_400_000);
  if (days <= 0) return 'kommer igen i dag';
  if (days === 1) return 'kommer igen i morgon';
  return `kommer igen om ${days} dagar`;
}

function ListWords({ senseIds, onRemove, onFirst }: { senseIds: string[]; onRemove: (senseId: string) => void; onFirst: (senseId: string) => void }) {
  const repo = getContent();
  const { ready } = useSensesReady(senseIds);
  const cards = useLiveQuery(() => getDb().cards.bulkGet(senseIds), [senseIds.join('|')], []);
  if (!ready) return <PageSkeleton />;
  const at = now().getTime();
  const fresh = senseIds.filter((_, i) => !cards[i]);
  return (
    <ul className="list card" style={{ padding: '0 12px' }} aria-label="Orden i listan">
      {senseIds.map((id, i) => {
        const ref = repo.getLex(id);
        if (!ref) return null;
        const card = cards[i];
        const level = card ? knowledgeLevel([card]) : null;
        // 1.21 (förslag 13): the new words are learned from the top, ten per round; "Först" moves a word there.
        const canFirst = !card && fresh[0] !== id;
        return (
          <li key={id} className="row word-list-row" style={{ gap: 6 }}>
            <a className="list-item grow" href={href({ name: 'dictionary', entryId: ref.entry.id })}>
              <span className="word-thumb"><WordImage senseId={id} size={44} label={ref.entry.lemma} mode="still" /></span>
              <span className="grow">
                <strong lang="sv">{ref.entry.lemma}</strong> <Ja text={ref.sense.ja} className="small ja-gloss" />
                {card && <><br /><span className="xsmall muted word-state">{level ? `${LEVEL_SV[level]} · ` : ''}{dueSv(card.due, at)}</span></>}
                {!card && fresh.indexOf(id) >= LEARN_BATCH && <><br /><span className="xsmall muted word-state">väntar till en senare runda</span></>}
              </span>
              <span className="badge">{card ? 'i repetition' : 'ny'}</span>
            </a>
            {canFirst && <button type="button" className="btn ghost small" aria-label={`Lär dig ${ref.entry.lemma} först`} onClick={() => onFirst(id)}>Först</button>}
            <button type="button" className="icon-btn" aria-label={`Ta bort ${ref.entry.lemma} ur listan`} onClick={() => onRemove(id)}><Icon name="close" size={16} /></button>
          </li>
        );
      })}
    </ul>
  );
}

export function ListScreen({ id }: { id: string }) {
  useEffect(() => { if (id === WANTED_LIST_ID) ensureWantedList().catch(() => undefined); }, [id]);
  const list = useLiveQuery(() => getDb().wordLists.get(id), [id], null);
  const [renaming, setRenaming] = useState(false);
  if (list === null) return <PageSkeleton />;
  if (!list) {
    return (
      <div className="stack">
        <PageHeader title="Mina listor" onBack={() => goBack({ name: 'lists' })} />
        <p className="muted">Listan finns inte längre.</p>
      </div>
    );
  }
  const remove = async () => {
    if (!(await askConfirm(`Ta bort listan ”${list.name}”? Orden ligger kvar i ordboken och i din repetition.`, { confirmLabel: 'Ta bort listan', danger: true }))) return;
    await deleteWordList(list.id);
    toast('Listan är borttagen');
    navigate({ name: 'lists' }, { replace: true });
  };
  const fixed = list.id === WANTED_LIST_ID;
  return (
    <div className="stack">
      <PageHeader title={list.name} onBack={() => goBack({ name: 'lists' })} />
      <p className="small muted" style={{ margin: 0 }}>{words(list.senseIds.length)}. {fixed ? 'Här samlas orden du väljer med ”Lär dig ordet nu” och ”Öva på valda ord”. ' : ''}Inlärda ord repeteras, nya ord lärs in uppifrån, högst {LEARN_BATCH} per runda. Tryck ”Först” på ett ord du behöver snart.</p>
      <button className="btn block" disabled={!list.senseIds.length} onClick={() => void practise(list.senseIds, list.id)}>Öva på listan</button>
      <div className="row wrap" style={{ gap: 8 }}>
        <button className="btn secondary small" onClick={() => { startSelecting(list.senseIds, list.id); navigate({ name: 'dictionary' }); }}><Icon name="plus" size={16} /> Lägg till eller ta bort ord</button>
        {!fixed && <button className="btn secondary small" onClick={() => setRenaming(true)}><Icon name="pencil" size={16} /> Byt namn</button>}
        {!fixed && <button className="btn ghost small" onClick={() => void remove()}><Icon name="close" size={16} /> Ta bort listan</button>}
      </div>
      {list.senseIds.length ? <ListWords senseIds={list.senseIds} onFirst={(sid) => void moveFirstInList(list.id, sid)} onRemove={(sid) => void updateWordList(list.id, { senseIds: list.senseIds.filter((x) => x !== sid) })} /> : <p className="muted small">Listan är tom. Tryck på ”Lägg till eller ta bort ord”.</p>}
      {renaming && <ListNameSheet title="Byt namn" initial={list.name} okLabel="Spara" onClose={() => setRenaming(false)} onSave={async (name) => { await updateWordList(list.id, { name }); setRenaming(false); }} />}
    </div>
  );
}
