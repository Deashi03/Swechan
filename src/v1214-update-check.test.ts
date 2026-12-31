/** 1.21.4: en öppen app letar efter nya versioner när man kommer tillbaka till den. */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { CHECK_GAP_MS, watchForUpdates } from './lib/updateCheck';

afterEach(() => { document.head.innerHTML = ''; vi.useRealTimers(); });

describe('looking for a new version', () => {
  it('asks the service worker when the app comes back, at most once a minute, and tells which script it runs', () => {
    vi.useFakeTimers();
    document.head.innerHTML = '<script type="module" src="./assets/index-abc.js"></script>';
    let t = 0;
    const post = vi.fn();
    const update = vi.fn(async () => undefined);
    const stop = watchForUpdates({ update, active: { postMessage: post } } as never, () => t);
    const back = () => document.dispatchEvent(new Event('visibilitychange'));
    back(); back();
    expect(post).toHaveBeenCalledTimes(1);
    expect(post).toHaveBeenCalledWith({ type: 'swechan-check-update', entry: './assets/index-abc.js' });
    t += CHECK_GAP_MS; back();
    expect(post).toHaveBeenCalledTimes(2);
    expect(update).toHaveBeenCalledTimes(2);
    stop(); t += CHECK_GAP_MS; back();
    expect(post).toHaveBeenCalledTimes(2);
  });
});
