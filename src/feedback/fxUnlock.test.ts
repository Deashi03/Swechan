/**
 * 1.5.1: when the effects engine is built, started and replaced (iPhone 17 home-screen app went silent again
 * after 1.5 built and started the engine on pointerdown).
 */
import { beforeAll, beforeEach, describe, expect, it, vi } from 'vitest';

class FakeParam { value = 0; setValueAtTime() {} exponentialRampToValueAtTime() {} }
class FakeNode { connect(n: unknown) { return n; } disconnect() {} }
let contexts: FakeCtx[] = [];
class FakeCtx {
  state = 'suspended';
  sampleRate = 48000;
  currentTime = 0;
  destination = new FakeNode();
  onstatechange: (() => void) | null = null;
  resumes = 0;
  closed = false;
  constructor() { contexts.push(this); }
  resume() { this.resumes++; this.state = 'running'; return Promise.resolve(); }
  suspend() { this.state = 'suspended'; return Promise.resolve(); }
  close() { this.closed = true; this.state = 'closed'; return Promise.resolve(); }
  createBuffer(ch: number, len: number) { return { getChannelData: () => new Float32Array(len), numberOfChannels: ch }; }
  createBufferSource() { return Object.assign(new FakeNode(), { buffer: null, loop: false, start() {}, stop() {} }); }
  createGain() { return Object.assign(new FakeNode(), { gain: new FakeParam() }); }
  createDynamicsCompressor() { return Object.assign(new FakeNode(), { threshold: new FakeParam(), ratio: new FakeParam(), attack: new FakeParam(), release: new FakeParam() }); }
  createConvolver() { return Object.assign(new FakeNode(), { buffer: null }); }
}

const fire = (type: string) => window.dispatchEvent(new Event(type));

describe('starting the sound on iPhone', () => {
  let fx: typeof import('./fx');
  const hide = (hidden: boolean) => {
    Object.defineProperty(document, 'visibilityState', { value: hidden ? 'hidden' : 'visible', configurable: true });
    document.dispatchEvent(new Event('visibilitychange'));
  };
  beforeAll(async () => {
    (window as unknown as { AudioContext: unknown }).AudioContext = FakeCtx;
    fx = await import('./fx');
  });
  beforeEach(() => {
    // Every test starts without an engine (hiding the app closes it).
    hide(true);
    hide(false);
    contexts = [];
  });

  it('pointerdown alone never builds or starts an engine', () => {
    fire('pointerdown');
    expect(contexts).toHaveLength(0);
  });

  it('the release builds and starts it, even if it already says "running"', () => {
    fire('pointerup');
    expect(contexts).toHaveLength(1);
    expect(contexts[0]!.resumes).toBe(1);
    expect(fx.audioState().startedByTap).toBe(true);
  });

  it('an engine the system interrupted is replaced at the next tap', () => {
    fire('pointerup');
    const first = contexts[0]!;
    first.state = 'interrupted';
    first.onstatechange?.();
    fire('pointerup');
    expect(first.closed).toBe(true);
    expect(contexts).toHaveLength(2);
    expect(fx.audioLog.entries.some((e) => e.text.includes('avbruten'))).toBe(true);
  });

  it('a "running" engine whose clock stands still is replaced', () => {
    const t = vi.spyOn(performance, 'now');
    t.mockReturnValue(1000);
    fire('pointerup');
    t.mockReturnValue(3000); // two seconds later, and the engine's clock has not moved
    fire('click');
    expect(contexts).toHaveLength(2);
    expect(contexts[0]!.closed).toBe(true);
    t.mockRestore();
  });

  it('a running engine whose clock moves is kept', () => {
    const t = vi.spyOn(performance, 'now');
    t.mockReturnValue(1000);
    fire('pointerup');
    contexts[0]!.currentTime = 2;
    t.mockReturnValue(3000);
    fire('click');
    expect(contexts).toHaveLength(1);
    t.mockRestore();
  });

  it('the engine is closed when the app is hidden and rebuilt at the next tap', () => {
    fire('pointerup');
    hide(true);
    hide(false);
    expect(contexts[0]!.closed).toBe(true);
    fire('pointerdown');
    expect(contexts).toHaveLength(1);
    fire('pointerup');
    expect(contexts).toHaveLength(2);
  });

  it('a sound without a tap does not build an engine', () => {
    fx.fx.tap();
    expect(contexts).toHaveLength(0);
  });
});
