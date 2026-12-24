/**
 * 1.19 (julklappen, B5 A): the guided tour on the real screens. The screen darkens except for a hole around the
 * thing that is shown (an SVG path with an even-odd hole, so taps in the hole reach the real element and taps on
 * the dark part reach nothing). Jonathan stands in a speech bubble above or below the hole, and speaks Japanese (1.20, beslut B1). The steps are data
 * (tour/steps.ts) and the place in the tour is saved (tour/tourState.ts).
 */
import { useEffect, useSyncExternalStore } from 'react';
import { TOUR_STEPS, actSteps, tourText, type TourStep } from '../../tour/steps';
import { isChristmasEve } from '../../config/gift';
import { now } from '../../lib/clock';
import { endTour, getTour, nextTourStep, subscribeTour } from '../../tour/tourState';
import { isFocusRoute, navigate, type Route } from '../app/router';
import { Spotlight } from './Spotlight';

export function TourOverlay({ route }: { route: Route }) {
  const tour = useSyncExternalStore(subscribeTour, getTour);
  const step = TOUR_STEPS[tour.step];
  // 1.20.15: the last step ends with the first module. If the module opened without the step noticing the tap, the
  // tour ends here, so that its last bubble is not shown again after the module.
  const inModule = tour.active && step?.id === 'start' && isFocusRoute(route);
  useEffect(() => { if (inModule) void endTour(false); }, [inModule]);
  if (!tour.active || tour.paused || isFocusRoute(route)) return null;
  if (!step) return null;
  return <TourStepView key={step.id} step={step} route={route} again={!!tour.again} />;
}

function TourStepView({ step, route, again }: { step: TourStep; route: Route; again: boolean }) {
  const text = tourText(step, { again, christmas: isChristmasEve(now()) });
  const onRoute = route.name === step.route.name;

  // The tap before (a tab, a menu) usually brings us to the step's screen. If it did not, go there.
  useEffect(() => {
    if (onRoute) return;
    const t = setTimeout(() => navigate(step.route), 700);
    return () => clearTimeout(t);
  }, [onRoute, step.route]);

  const advance = () => {
    // The menu rows are shown in the drawer: close it before the tab bar is shown.
    if (step.id === 'menu-rows') document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' }));
    // 1.20.1: act 2 is the tutorial module. The tour waits on this step while she does it (it is not shown on the
    // module's screens) and goes on when the module says so (ui/screens/Tutorial.tsx).
    if (step.open) { navigate(step.open); return; }
    void nextTourStep();
  };
  // 1.20: the dots count the steps of the act, not of the whole introduction.
  // 1.20.2: in act 3 they count the steps of the station.
  const act = step.station ? TOUR_STEPS.filter((s) => s.station === step.station) : actSteps(step.act);
  const inAct = act.indexOf(step);

  return (
    <Spotlight
      id={step.id}
      label="Rundtur i Swechan"
      target={step.target}
      ready={onRoute}
      advance={step.advance}
      ja={text.ja}
      sv={text.sv}
      avatar={step.avatar}
      dots={<span aria-label={`Steg ${inAct + 1} av ${act.length}`} style={{ display: 'contents' }}>{act.map((s, i) => <span key={s.id} className={i === inAct ? 'on' : i < inAct ? 'done' : ''} />)}</span>}
      onAdvance={advance}
    />
  );
}
