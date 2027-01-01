/** 1.21.5: Spela in dig själv i Safari, som nekar mikrofonen när sidans ljudsession är "playback". */
import { act, cleanup, fireEvent, render, screen } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { setupTestEnv } from './test/helpers';
import { SelfRecord } from './ui/components/SelfRecord';

let refuse: DOMException | null = null;
let track: { live: boolean; stop(): void };
const session = {
  value: 'auto',
  get type() { return this.value; },
  // As in Safari: a type that cannot record ends the microphone track.
  set type(t: string) { this.value = t; if (t !== 'play-and-record' && t !== 'auto' && track) track.live = false; },
};
const getUserMedia = vi.fn(async () => {
  if (refuse) throw refuse;
  if (session.type !== 'auto' && session.type !== 'play-and-record') throw new DOMException('AudioSession category is not compatible with audio capture.', 'InvalidStateError');
  track = { live: true, stop() { this.live = false; } };
  return { getTracks: () => [track] };
});
class FakeRecorder {
  state = 'inactive';
  mimeType = 'audio/mp4';
  ondataavailable: ((e: { data: Blob }) => void) | null = null;
  onstop: (() => void) | null = null;
  start() { this.state = 'recording'; }
  stop() {
    this.state = 'inactive';
    if (track.live) this.ondataavailable?.({ data: new Blob(['ljud']) });
    this.onstop?.();
  }
}

const tap = async (name: RegExp) => {
  const b = screen.getByRole('button', { name });
  await act(async () => { for (const e of ['pointerDown', 'pointerUp', 'click'] as const) fireEvent[e](b); });
};

describe('1.21.5: Spela in dig själv', () => {
  beforeEach(async () => {
    await setupTestEnv();
    refuse = null;
    session.value = 'auto';
    vi.stubGlobal('MediaRecorder', FakeRecorder);
    Object.defineProperty(navigator, 'mediaDevices', { value: { getUserMedia }, configurable: true });
    Object.defineProperty(navigator, 'audioSession', { value: session, configurable: true });
    URL.createObjectURL = () => 'blob:x';
    URL.revokeObjectURL = () => {};
  });
  afterEach(() => {
    cleanup();
    vi.unstubAllGlobals();
    delete (navigator as unknown as Record<string, unknown>).mediaDevices;
    delete (navigator as unknown as Record<string, unknown>).audioSession;
  });

  it('spelar in fast appens ljud har satt sessionen till playback, och återställer den efteråt', async () => {
    render(<SelfRecord text="spektakulär" />);
    fireEvent.pointerUp(document.body);
    expect(session.type).toBe('playback');
    await tap(/Spela in dig själv/);
    expect(session.type).toBe('play-and-record');
    expect(track.live).toBe(true);
    // The tap that stops the recording must not end the track before the sound is saved.
    await tap(/Spelar in/);
    expect(screen.getByRole('button', { name: 'Lyssna på dig' })).toBeTruthy();
    expect(track.live).toBe(false);
    expect(session.type).toBe('playback');
  });

  it('säger bara att mikrofonen inte är tillåten när den är nekad', async () => {
    render(<SelfRecord text="kök" />);
    refuse = new DOMException('', 'NotAllowedError');
    await tap(/Spela in dig själv/);
    expect(screen.getByText(/inte tillåten/)).toBeTruthy();
    refuse = new DOMException('', 'NotReadableError');
    await tap(/Spela in dig själv/);
    expect(screen.queryByText(/inte tillåten/)).toBeNull();
    expect(screen.getByText(/startade inte/)).toBeTruthy();
    expect(session.type).toBe('playback');
  });

  it('släpper mikrofonen när man lämnar ordet under inspelningen', async () => {
    const { unmount } = render(<SelfRecord text="kök" />);
    await tap(/Spela in dig själv/);
    unmount();
    expect(track.live).toBe(false);
    expect(session.type).toBe('playback');
  });
});
