/**
 * 1.5 (U2): the settings controls – an iOS-style switch, a slider that fills up to its value and a segmented choice.
 * The switch is still an <input type="checkbox"> (role, keyboard and tests unchanged), only drawn differently.
 */
import type { ReactNode } from 'react';

export function SettingSwitch({ label, hint, checked, onChange }: { label: ReactNode; hint?: ReactNode; checked: boolean; onChange: (v: boolean) => void }) {
  return (
    <label className="setting">
      <span className="setting-text"><span>{label}</span>{hint && <span className="xsmall muted">{hint}</span>}</span>
      <input type="checkbox" className="switch" checked={checked} onChange={(e) => onChange(e.target.checked)} />
    </label>
  );
}

export function SettingSlider({ label, hint, value, min, max, step, onChange, ariaLabel }: { label: ReactNode; hint?: ReactNode; value: number; min: number; max: number; step: number; onChange: (v: number) => void; ariaLabel: string }) {
  const pct = `${Math.round(((value - min) / (max - min)) * 100)}%`;
  return (
    <div className="setting-col">
      <span className="setting-text"><span>{label}</span>{hint && <span className="xsmall muted">{hint}</span>}</span>
      <input type="range" className="slider" min={min} max={max} step={step} value={value} onChange={(e) => onChange(Number(e.target.value))} aria-label={ariaLabel} style={{ ['--pct' as string]: pct }} />
    </div>
  );
}

export function Segmented<T extends string>({ value, options, onChange, label }: { value: T; options: { value: T; label: string }[]; onChange: (v: T) => void; label: string }) {
  return (
    <div className="seg" role="group" aria-label={label}>
      {options.map((o) => <button key={o.value} type="button" aria-pressed={o.value === value} onClick={() => onChange(o.value)}>{o.label}</button>)}
    </div>
  );
}
