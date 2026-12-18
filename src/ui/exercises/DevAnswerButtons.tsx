/**
 * 1.4.1 (produktägarens önskemål 11 december): two developer shortcuts in every question, "Test: rätt"
 * and "Test: fel", so features after an answer can be tested quickly. Only visible with the developer
 * tools (devConfig.toolsEnabled) and the switch "Testknappar i frågorna" in Utvecklarverktyg.
 * 1.4.3: also in "dra ord till betydelse" (MatchView) and "en eller ett" (GenderView).
 * To remove: delete this file, the <DevAnswerButtons> lines and the devRight/devWrong/devAnswer helpers in
 * ExerciseView.tsx, MatchView.tsx and GenderView.tsx, and `answerButtons`
 * in src/dev/devTools.ts and DevTools.tsx.
 */
import { devConfig } from '../../config/appConfig';
import { getDevState } from '../../dev/devTools';

export const devAnswerButtonsOn = () => devConfig.toolsEnabled && getDevState().answerButtons;

/** 1.18.3 (system 8): the row keeps its place for the whole question, `off` only hides it, so nothing in the
 *  question moves when the buttons become usable or the answer is given. */
export function DevAnswerButtons({ onRight, onWrong, off = false }: { onRight: () => void; onWrong: () => void; off?: boolean }) {
  if (!devAnswerButtonsOn()) return null;
  return (
    <div className="row dev-answer" role="group" aria-label="Testknappar (utvecklare)" aria-hidden={off || undefined} inert={off} style={{ gap: 8, justifyContent: 'center', visibility: off ? 'hidden' : undefined }}>
      <button type="button" className="btn ghost small" style={{ border: '1px dashed var(--c-border, #bbb)' }} onPointerDown={(e) => e.preventDefault()} onClick={onRight}>Test: rätt</button>
      <button type="button" className="btn ghost small" style={{ border: '1px dashed var(--c-border, #bbb)' }} onPointerDown={(e) => e.preventDefault()} onClick={onWrong}>Test: fel</button>
    </div>
  );
}
