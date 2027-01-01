/**
 * Ljud och partiklar (1.0; vibrationen användes aldrig och togs bort i 1.19). Kopierat från japanska appen (Japanskan- 0.15, src/fx.ts)
 * med så få ändringar som möjligt, så att samma fil kan följa med mellan repona:
 *  - filen importerar inget ur appen; inställningarna sätts med `setFxSettings` (se fxBridge.ts),
 *  - uppläsning och tema är borttagna (Swechan har egen talmotor i src/audio/speech.ts),
 *  - "minska rörelse" följer Swechans tre lägen (system, minska, full) via klasserna på <html>.
 */
import { noteStep } from './letters'
import { milestoneLevel, streakTier } from './combo'

export type FxSettings = { sound: boolean; audioLag: number }
let fxSettings: FxSettings = { sound: true, audioLag: 0 }
const getSnap = () => ({ settings: fxSettings })
/** Inställningarna för ljud. Anropas när användaren ändrar dem. */
export function setFxSettings(s: FxSettings) {
  fxSettings = s
  if (!s.sound && engine?.ctx.state === 'running') void engine.ctx.suspend()
  syncLag()
}


// ---------------------------------------------------------------- Ljud

interface Engine { ctx: AudioContext; out: AudioNode; wet: AudioNode; noise: AudioBuffer }
let engine: Engine | null = null

/** Bygger ljudkedjan: allt går genom en kompressor (jämn nivå) och en liten del genom
 *  ett syntetiskt rumseko, vilket ger ljuden kropp i stället för torra pip. */
function build(existing?: AudioContext): Engine {
  const Ctor = window.AudioContext ?? (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext
  // 'interactive' ber om minsta möjliga fördröjning mellan kod och högtalare.
  let ctx: AudioContext
  if (existing) ctx = existing
  else
    try {
      ctx = new Ctor({ latencyHint: 'interactive' })
    } catch {
      ctx = new Ctor()
    }
  const comp = ctx.createDynamicsCompressor()
  comp.threshold.value = -18
  comp.ratio.value = 4
  comp.attack.value = 0.003
  comp.release.value = 0.2
  const master = ctx.createGain()
  master.gain.value = 0.9
  master.connect(comp).connect(ctx.destination)

  // 1.5: the noise behind the echo and the shared noise are computed once per sample rate and copied into
  // each new engine, so that the first tap after the app returns from the background does not compute them.
  const data = noiseData(ctx.sampleRate)
  const len = data.impulse[0]!.length
  const impulse = ctx.createBuffer(2, len, ctx.sampleRate)
  for (let ch = 0; ch < 2; ch++) impulse.getChannelData(ch).set(data.impulse[ch]!)
  const reverb = ctx.createConvolver()
  reverb.buffer = impulse
  const wet = ctx.createGain()
  wet.gain.value = 0.22
  wet.connect(reverb).connect(master)
  // Ett delat brus som alla brusljud klipper ur, i stället för att skapa nytt varje gång.
  const noise = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate)
  noise.getChannelData(0).set(data.noise)

  return { ctx, out: master, wet, noise }
}

let noiseCache: { rate: number; impulse: Float32Array[]; noise: Float32Array } | null = null
function noiseData(rate: number) {
  if (noiseCache?.rate === rate) return noiseCache
  const len = Math.floor(rate * 1.4)
  const impulse = [0, 1].map(() => {
    const d = new Float32Array(len)
    for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3.2)
    return d
  })
  const noise = new Float32Array(rate)
  for (let i = 0; i < noise.length; i++) noise[i] = Math.random() * 2 - 1
  noiseCache = { rate, impulse, noise }
  return noiseCache
}

// Mobiler stänger av ljudutgången efter en stunds tystnad, och nästa ljud kommer då för
// sent – efter animationen det hör till. Under ett pass spelas därför en helt tyst signal
// (bara nollor, inget brus) som håller utgången vaken. Utanför pass stängs ljudet av helt.
let keepAlive: AudioBufferSourceNode | null = null
let sessionActive = false
let sleepTimer: ReturnType<typeof setTimeout> | undefined

function startKeepAlive() {
  if (!engine || keepAlive) return
  const src = engine.ctx.createBufferSource()
  src.buffer = engine.ctx.createBuffer(1, engine.ctx.sampleRate, engine.ctx.sampleRate)
  src.loop = true
  src.connect(engine.ctx.destination)
  src.start()
  keepAlive = src
}

function stopKeepAlive() {
  try {
    keepAlive?.stop()
  } catch {
    /* redan stoppad */
  }
  keepAlive?.disconnect()
  keepAlive = null
}

/** Ett pass börjar: ljudet hålls redo så att effekterna kommer i takt med animationerna. */
export function audioSessionStart() {
  sessionActive = true
  clearTimeout(sleepTimer)
  if (engine) startKeepAlive()
}

/** Ett pass är slut: när sista ljudet klingat ut (`afterMs`) stängs ljudmotorn av helt. */
export function audioSessionEnd(afterMs = 0) {
  sessionActive = false
  clearTimeout(sleepTimer)
  // 1.5: music that is still playing (the finish) is never cut off when the session closes early.
  afterMs = Math.max(afterMs, musicUntil - performance.now())
  sleepTimer = setTimeout(() => {
    if (sessionActive) return
    stopKeepAlive()
    if (engine?.ctx.state === 'running') void engine.ctx.suspend()
    // 1.5.1: the audio session stays on "playback". Switching it back and forth between sessions can leave a
    // home-screen app on iPhone without sound until it is restarted.
  }, afterMs)
}

/** När den senast startade musiken (avslutningen) har klingat ut, i performance.now()-tid. */
let musicUntil = 0

/** Stänger ljudmotorn helt. Nästa tryckning bygger en ny (1.4.2, se nedan). */
function dropEngine(reason: string) {
  stopKeepAlive()
  const old = engine
  engine = null
  resumeAskedAt = 0
  gestureStarted = false
  needsRebuild = ''
  strings.clear()
  if (old) {
    audioLog.add(`motorn stängd: ${reason}`)
    void old.ctx.close().catch(() => {})
  }
}

/** 1.21.5: mikrofonen används (Spela in dig själv). Då byggs ingen motor, och ljudsessionen lämnas i fred. */
let capturing = false
let typeBefore = ''
const navAudioSession = () => (navigator as unknown as { audioSession?: { type: string } }).audioSession

/** 1.21.5: lämnar över ljudet till mikrofonen; anropas före getUserMedia. Safari nekar mikrofonen, även med
 *  tillstånd, när sidans ljudsession är "playback" (som `unlock` sätter), och avslutar en pågående inspelning
 *  om sessionen byts tillbaka. Motorn stängs, så att nästa tryckning efteråt bygger en ny. */
export function beginCapture() {
  if (capturing) return
  capturing = true
  clearTimeout(sleepTimer)
  dropEngine('mikrofonen tar över')
  const session = navAudioSession()
  if (!session) return
  typeBefore = session.type
  session.type = 'play-and-record'
  audioLog.add('ljudsession: play-and-record')
}

/** 1.21.5: mikrofonen är släppt; ljudsessionen blir som före inspelningen. */
export function endCapture() {
  if (!capturing) return
  capturing = false
  const session = navAudioSession()
  if (!session) return
  session.type = typeBefore
  audioLog.add(`ljudsession: ${typeBefore}`)
}

/** När en tryckning senast bad ljudet att starta utan att det ännu har startat. */
let resumeAskedAt = 0
/** 1.5.1: the current engine has been started inside a real tap (pointerup, touchend, click, keydown). */
let gestureStarted = false
/** 1.5.1: why the engine must be replaced at the next tap ('' = it need not). */
let needsRebuild = ''
/** 1.5.1: the engine's clock at the last tap, to see that a "running" engine really runs. */
let clockSeen = { ctx: 0, wall: 0 }

/** Bygger en ny motor och följer dess tillstånd (iPhone: "interrupted" efter samtal, Siri och andra appar). */
function newEngine(): Engine {
  const e = build()
  audioCounters.builds++
  audioLog.add(`ny motor (${e.ctx.sampleRate} Hz, ${e.ctx.state})`)
  e.ctx.onstatechange = () => {
    if (engine !== e) return
    const st = e.ctx.state as string
    audioLog.add(`motorn: ${st}`)
    if (st === 'interrupted') needsRebuild = 'avbruten av systemet'
  }
  clockSeen = { ctx: e.ctx.currentTime, wall: performance.now() }
  return e
}

/** iPhone spelar bara upp ljud som startats av en tryckning, och tystar webbljud när
 *  ringsignalen är avstängd. Därför väcks ljudet vid varje tryckning, och appen ber om
 *  att få spela upp som en vanlig mediaapp.
 *
 *  1.4.2 (iPhone 17, iOS 26): en tryckning räknas först när fingret släpps (pointerup,
 *  touchend, click), inte vid pointerdown. Ljudmotorn kan dessutom fastna så att resume()
 *  aldrig blir klar, särskilt i hemskärmsappar som har legat i bakgrunden. Står den
 *  fortfarande still vid nästa tryckning byggs en ny, och när appen göms stängs motorn helt
 *  i stället för att pausas.
 *
 *  1.5.1: 1.5 byggde och startade motorn redan vid pointerdown, och hoppade sedan över
 *  släppet om motorn sade "running". På iPhone kan en motor som startats utan riktig
 *  tryckning säga "running" och ändå vara tyst, och då startades den aldrig på riktigt.
 *  Nu byggs och startas motorn bara vid släppet (pointerdown väcker bara en motor som redan
 *  startats på riktigt). En motor byts också ut om iPhone har avbrutit den, eller om den
 *  säger "running" men dess klocka står still. Ljudsessionen står kvar på "playback". */
function unlock(gesture: boolean) {
  if (capturing || !getSnap().settings.sound) return
  try {
    if (!gesture) {
      // pointerdown: only wake an engine that a real tap has started; never build or replace one here.
      if (engine && gestureStarted && engine.ctx.state !== 'running') void engine.ctx.resume().catch(() => {})
      return
    }
    const session = navAudioSession()
    if (session && session.type !== 'playback') {
      session.type = 'playback'
      audioLog.add('ljudsession: playback')
    }
    if (engine) {
      const st = engine.ctx.state as string
      const now = performance.now()
      const stalled = st === 'running' && now - clockSeen.wall > 800 && engine.ctx.currentTime - clockSeen.ctx < 0.05
      if (needsRebuild) dropEngine(needsRebuild)
      else if (stalled) dropEngine('klockan stod still')
      else if (st !== 'running' && resumeAskedAt && now - resumeAskedAt > 400) dropEngine('resume blev aldrig klar')
    }
    const fresh = !engine
    engine ??= newEngine()
    const { ctx } = engine
    if (fresh && sessionActive) prepareHarp()
    if (ctx.state !== 'running' || !gestureStarted) {
      resumeAskedAt ||= performance.now()
      const e = engine
      void ctx.resume().then(
        () => { if (engine === e) resumeAskedAt = 0 },
        (err: unknown) => audioLog.add(`resume nekades: ${err instanceof Error ? err.name : String(err)}`),
      )
      const src = ctx.createBufferSource()
      src.buffer = ctx.createBuffer(1, 1, 22050)
      src.connect(ctx.destination)
      src.start(0)
      gestureStarted = true
    } else resumeAskedAt = 0
    clockSeen = { ctx: ctx.currentTime, wall: performance.now() }
    // 1.5: the output is kept awake while the app is in use, not only during a session: a sleeping output
    // wakes up too late for the sound that follows the tap. Outside a session it sleeps after a minute.
    startKeepAlive()
    if (!sessionActive) {
      clearTimeout(sleepTimer)
      sleepTimer = setTimeout(() => {
        if (sessionActive || performance.now() < musicUntil) return
        stopKeepAlive()
        if (engine?.ctx.state === 'running') void engine.ctx.suspend()
      }, IDLE_SLEEP_MS)
    }
    measureLatency()
    syncLag()
  } catch (err) {
    audioLog.add(`fel i ljudstarten: ${err instanceof Error ? err.message : String(err)}`)
  }
}
/** Hur länge ljudet hålls vaket utanför ett pass efter senaste tryckningen.
 *  1.20.4: fem minuter (förut en). Efter en minuts läsning hade utgången somnat, och ljudet till nästa
 *  tryck kom först när den hade vaknat. */
export const IDLE_SLEEP_MS = 300_000

/** 1.20.4: bygger ljudmotorn i förväg (vid start och när appen visas igen), utan att starta den. Förut byggdes
 *  den i det första trycket, som då fick vänta på bygget. Den startas som förut bara av en riktig tryckning. */
export function prebuildAudio() {
  if (engine || capturing || !getSnap().settings.sound || typeof window === 'undefined') return
  if (typeof document !== 'undefined' && document.visibilityState === 'hidden') return
  if (!(window.AudioContext ?? (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext)) return
  try {
    engine = newEngine()
    gestureStarted = false
  } catch (err) {
    engine = null
    audioLog.add(`motorn kunde inte byggas i förväg: ${err instanceof Error ? err.message : String(err)}`)
  }
}

if (typeof window !== 'undefined') {
  // 1.5: pointerdown wakes an engine early, so it runs when the answer is counted on release. 1.5.1: the engine
  // is only built and started on release (pointerup, touchend, click) or a key, which iOS counts as a tap.
  for (const ev of ['pointerdown', 'pointerup', 'touchend', 'click', 'keydown'] as const) window.addEventListener(ev, onInput, { capture: true, passive: true })
  // Spara batteri när appen inte syns; ljudet byggs upp igen vid nästa tryckning.
  document.addEventListener('visibilitychange', () => {
    audioLog.add(`appen ${document.visibilityState === 'hidden' ? 'göms' : 'visas'}`)
    if (document.visibilityState === 'hidden') dropEngine('appen göms')
    else idleRun(prebuildAudio, 300)
  })
  // 1.5.1: a page restored from the back/forward cache, or frozen without a visibility change, starts afresh too.
  window.addEventListener('pagehide', () => dropEngine('sidan lämnas'))
  window.addEventListener('pageshow', (e) => { if ((e as PageTransitionEvent).persisted) { dropEngine('sidan återställd'); idleRun(prebuildAudio, 300) } })
  // 1.5: the echo's noise is computed when the browser is idle after start, not in the first tap.
  idleRun(() => { noiseData(48000); prebuildAudio() }, 1500)
}

/** Kör när webbläsaren har en ledig stund (Safari före 18: efter `ms`). */
function idleRun(run: () => void, ms: number) {
  const ric = (window as unknown as { requestIdleCallback?: (cb: () => void, o?: { timeout: number }) => void }).requestIdleCallback
  if (ric) ric(run, { timeout: 5000 })
  else setTimeout(run, ms)
}

/** One tap fires up to four events; once the engine runs and was started by a real tap, the later ones have
 *  nothing to do (unless it must be replaced). */
function onInput(e: Event) {
  if (e.type === 'pointerdown') {
    syncLog.press(performance.now())
    unlock(false)
    return
  }
  if (engine && gestureStarted && !needsRebuild && engine.ctx.state === 'running' && keepAlive && e.type !== 'keydown') {
    const now = performance.now()
    if (now - clockSeen.wall < 800 || engine.ctx.currentTime - clockSeen.ctx >= 0.05) {
      clockSeen = { ctx: engine.ctx.currentTime, wall: now }
      return
    }
  }
  unlock(true)
}

// ---------------------------------------------------------------- Ljuddiagnos (1.5.1)

/** A short log of what the sound engine and the speech did, for the developer panel ("Ljuddiagnos"). */
export const audioLog = {
  entries: [] as { at: number; text: string }[],
  add(text: string) {
    this.entries = [{ at: Date.now(), text }, ...this.entries].slice(0, 40)
  },
}
export const audioCounters = { builds: 0 }

/** Everything the panel shows about the effects engine right now. */
export function audioState() {
  const ctx = engine?.ctx as (AudioContext & { outputLatency?: number }) | undefined
  const session = (navigator as unknown as { audioSession?: { type: string; state?: string } }).audioSession
  return {
    sound: getSnap().settings.sound,
    engine: ctx ? (ctx.state as string) : 'ingen motor',
    sampleRate: ctx?.sampleRate ?? 0,
    clock: ctx ? Math.round(ctx.currentTime * 10) / 10 : 0,
    startedByTap: gestureStarted,
    keepAlive: !!keepAlive,
    sessionActive,
    audioSession: session ? `${session.type}${session.state ? ` (${session.state})` : ''}` : 'stöds inte',
    builds: audioCounters.builds,
    pendingRebuild: needsRebuild,
  }
}

/** Replace the engine now (the panel's button; it is pressed, so this is a real tap). */
export function rebuildAudio() {
  dropEngine('byggs om för hand')
  unlock(true)
}

// ---------------------------------------------------------------- Ljudsynk (1.5)

/** The output delay iPhone does not report: measured from getOutputTimestamp, smoothed (ms). */
let measuredMs = 0
function measureLatency() {
  const ctx = engine?.ctx as (AudioContext & { getOutputTimestamp?: () => AudioTimestamp }) | undefined
  if (!ctx || ctx.state !== 'running' || !ctx.getOutputTimestamp) return
  try {
    const ts = ctx.getOutputTimestamp()
    if (!ts.contextTime || !ts.performanceTime) return
    // What is heard now was scheduled for contextTime when performanceTime was now; ctx.currentTime is what
    // is being scheduled. The difference is the time from a scheduled sound to the ear.
    const heardNow = ts.contextTime + (performance.now() - ts.performanceTime) / 1000
    const ms = (ctx.currentTime - heardNow) * 1000
    if (!(ms >= 0 && ms < 400)) return
    measuredMs = measuredMs ? measuredMs * 0.7 + ms * 0.3 : ms
  } catch {
    /* inte tillgängligt */
  }
}

export type SyncEntry = { at: number; press?: number; ms?: number; state: string; lag: number; reported: number; measured: number }
const SYNC_MAX = 12
export const syncLog = {
  entries: [] as SyncEntry[],
  lastPress: 0,
  press(t: number) { this.lastPress = t },
  /** A sound was scheduled: how long after the finger came down, and what the engine looked like. */
  sound() {
    const t = performance.now()
    const ctx = engine?.ctx as (AudioContext & { outputLatency?: number }) | undefined
    const press = this.lastPress && t - this.lastPress < 2000 ? this.lastPress : undefined
    this.entries = [{
      at: Date.now(), press: press && Math.round(t - press), state: ctx?.state ?? 'ingen motor', lag: lagMs(),
      reported: ctx ? Math.round(((ctx.baseLatency || 0) + (ctx.outputLatency || 0)) * 1000) : 0, measured: Math.round(measuredMs),
    }, ...this.entries].slice(0, SYNC_MAX)
    this.lastPress = 0
  },
}

/** Hur många millisekunder ljudet når örat efter att det startats. Enheten rapporterar
 *  sin egen fördröjning; därtill kommer det användaren ställt in själv. Animationer som
 *  hör ihop med ett ljud väntar lika länge, så att de syns och hörs samtidigt. */
export function lagMs(): number {
  const settings = getSnap().settings
  if (!settings.sound) return 0
  const ctx = engine?.ctx as (AudioContext & { outputLatency?: number }) | undefined
  const reported = ctx ? ((ctx.baseLatency || 0) + (ctx.outputLatency || 0)) * 1000 : 0
  // 1.5: iPhone often reports almost nothing; the measured delay is used when it is larger.
  const device = Math.max(reported, measuredMs)
  return Math.round(Math.min(400, Math.max(0, device + (settings.audioLag || 0))))
}

/** Lägger fördröjningen i en CSS-variabel som stilmallen använder för sina animationer. */
let lagShown = ''
export function syncLag() {
  if (typeof document === 'undefined') return
  // Variabeln sitter på sidans rot, så att ändra den räknar om stilen för hela sidan. Den
  // skrivs därför bara när värdet faktiskt har ändrats (funktionen anropas vid varje tryckning).
  const value = lagMs() + 'ms'
  if (value === lagShown) return
  lagShown = value
  document.documentElement.style.setProperty('--lag', value)
}

/** Satt när ljud renderas offline (för mätning och ljudprov) i stället för att spelas upp. */
let override: Engine | null = null

function audio(): Engine | null {
  if (override) return override
  if (!getSnap().settings.sound) return null
  // A sound that is not played right after a tap (a timer, the end of a reading) may only wake the engine.
  // 1.20.4: nor may it use an engine that was built ahead and that no tap has started yet: its clock stands
  // still, so the sound would be kept and heard at the first tap instead.
  if (!engine || !gestureStarted) return null
  if (engine.ctx.state !== 'running') void engine.ctx.resume().catch(() => {})
  return engine
}

interface ToneOpts { type?: OscillatorType; gain?: number; slideTo?: number; attack?: number; wet?: number }

function tone(freq: number, start: number, dur: number, opts: ToneOpts = {}) {
  const e = audio()
  if (!e) return
  const t = e.ctx.currentTime + start
  const osc = e.ctx.createOscillator()
  const g = e.ctx.createGain()
  osc.type = opts.type ?? 'sine'
  osc.frequency.setValueAtTime(freq, t)
  if (opts.slideTo) osc.frequency.exponentialRampToValueAtTime(opts.slideTo, t + dur)
  g.gain.setValueAtTime(0.0001, t)
  g.gain.exponentialRampToValueAtTime(opts.gain ?? 0.2, t + (opts.attack ?? 0.006))
  g.gain.exponentialRampToValueAtTime(0.0001, t + dur)
  osc.connect(g)
  g.connect(e.out)
  if (opts.wet !== 0) {
    const send = e.ctx.createGain()
    send.gain.value = opts.wet ?? 1
    g.connect(send).connect(e.wet)
  }
  osc.start(t)
  osc.stop(t + dur + 0.05)
}

/** Kort brusstöt genom ett filter – används för anslag, svep och "luft". */
function noise(start: number, dur: number, opts: { from: number; to?: number; q?: number; gain?: number; type?: BiquadFilterType; attack?: number }) {
  const e = audio()
  if (!e) return
  const t = e.ctx.currentTime + start
  const src = e.ctx.createBufferSource()
  src.buffer = e.noise
  const f = e.ctx.createBiquadFilter()
  f.type = opts.type ?? 'bandpass'
  f.Q.value = opts.q ?? 1.2
  f.frequency.setValueAtTime(opts.from, t)
  if (opts.to) f.frequency.exponentialRampToValueAtTime(opts.to, t + dur)
  const g = e.ctx.createGain()
  g.gain.setValueAtTime(0.0001, t)
  g.gain.exponentialRampToValueAtTime(opts.gain ?? 0.1, t + (opts.attack ?? Math.min(0.02, dur / 3)))
  g.gain.exponentialRampToValueAtTime(0.0001, t + dur)
  src.connect(f).connect(g).connect(e.out)
  src.start(t, Math.random() * Math.max(0, 1 - dur), dur + 0.05)
}

/** Marimbaliknande ton: grundton, en snabbt avklingande överton och ett litet anslag. */
function mallet(freq: number, start: number, dur = 0.5, gain = 0.3) {
  tone(freq, start, dur, { gain, attack: 0.004 })
  tone(freq * 4, start, dur * 0.22, { gain: gain * 0.28, attack: 0.002 })
  tone(freq * 2.01, start, dur * 0.5, { gain: gain * 0.12 })
  noise(start, 0.018, { from: Math.min(freq * 3, 6000), gain: gain * 0.25, q: 0.8 })
}

/** Glittrande skimmer ovanpå en ton. */
function sparkle(freq: number, start: number, count = 4, gain = 0.06) {
  for (let i = 0; i < count; i++) tone(freq * (1 + i * 0.5), start + i * 0.045, 0.28, { gain: gain * (1 - i * 0.15), type: 'triangle' })
}

// Harpa: en knäppt sträng enligt Karplus–Strong. En kort brusstöt får cirkulera i en
// fördröjningsslinga som är exakt en svängning lång och mjukas upp för varje varv – det
// ger den naturliga, avklingande strängklangen. Varje ton räknas ut en gång och sparas.
const strings = new Map<number, AudioBuffer>()

function stringBuffer(ctx: AudioContext, freq: number): AudioBuffer {
  const key = Math.round(freq * 10)
  const cached = strings.get(key)
  if (cached) return cached
  const sr = ctx.sampleRate
  const total = Math.floor(sr * 2.6)
  const period = Math.max(2, Math.round(sr / freq))
  const ring = new Float32Array(period)
  for (let i = 0; i < period; i++) ring[i] = Math.random() * 2 - 1
  // Mjukare anslag (fingertopp i stället för plektrum): jämna ut bruset några varv.
  for (let pass = 0; pass < 3; pass++) for (let i = 0; i < period; i++) ring[i] = (ring[i]! + ring[(i + 1) % period]!) / 2
  const buffer = ctx.createBuffer(1, total, sr)
  const out = buffer.getChannelData(0)
  // Höga strängar tappar energi fortare per sekund, så de får klinga lite längre per varv.
  const keepEnergy = 0.9935 + 0.0055 * Math.min(1, freq / 1400)
  let peak = 0
  for (let i = 0, at = 0; i < total; i++) {
    const next = (at + 1) % period
    const v = ring[at]!
    out[i] = v
    ring[at] = keepEnergy * 0.5 * (v + ring[next]!)
    at = next
    if (Math.abs(v) > peak) peak = Math.abs(v)
  }
  const fade = Math.floor(sr * 0.25)
  for (let i = 0; i < total; i++) out[i] = (out[i]! / (peak || 1)) * (i > total - fade ? (total - i) / fade : 1)
  strings.set(key, buffer)
  // Cachen hålls liten (ett par tiotal toner) så att minnet inte växer.
  if (strings.size > 56) strings.delete(strings.keys().next().value as number)
  return buffer
}

function harp(freq: number, start: number, gain = 0.2) {
  const e = audio()
  if (!e) return
  const src = e.ctx.createBufferSource()
  src.buffer = stringBuffer(e.ctx, freq)
  const g = e.ctx.createGain()
  g.gain.value = gain
  const send = e.ctx.createGain()
  send.gain.value = 1.4
  src.connect(g)
  g.connect(e.out)
  g.connect(send).connect(e.wet)
  src.start(e.ctx.currentTime + start)
}

// Avslutningens toner, i halvtoner från C5.
const HARP_GLISS = [-24, -22, -20, -17, -15, -12, -10, -8, -5, -3, 0, 2, 4, 7, 9, 12]
const HARP_FINALE = [-12, -8, -5, 0, 4, 7, 12, 16, 19, 24, 28, 31, 36]
const CHORDS = [
  { at: 0.6, bass: -24, harp: [-12, -5, 0, 4, 7, 12], bell: 16, mallets: [0, 4, 7, 12] }, // C
  { at: 1.2, bass: -19, harp: [-19, -12, -7, -3, 0, 5], bell: 17, mallets: [5, 9, 12] }, // F
  { at: 1.8, bass: -17, harp: [-17, -10, -5, -1, 2, 7], bell: 19, mallets: [7, 11, 14] }, // G
]
/** När slutackordet slår. Animationerna i sammanfattningen är tajmade mot samma tider. */
export const FINALE_AT = 2.4
export const HIT_TIMES = [...CHORDS.map((c) => c.at), FINALE_AT]

/** Räknar ut harpans strängar i förväg, lite i taget, så att avslutningen startar direkt. */
export function prepareHarp() {
  if (!getSnap().settings.sound || !engine) return
  const ctx = engine.ctx
  const notes = [...new Set([...HARP_GLISS, ...HARP_FINALE, ...CHORDS.flatMap((c) => c.harp)])]
  // En sträng i taget, när webbläsaren har en ledig stund, så att det inte stör frågorna.
  const idle = (run: () => void) => {
    const ric = (window as unknown as { requestIdleCallback?: (cb: () => void, o?: { timeout: number }) => void }).requestIdleCallback
    if (ric) ric(run, { timeout: 4000 })
    else setTimeout(run, 60)
  }
  const next = (i: number) => {
    if (i >= notes.length) return
    stringBuffer(ctx, note(notes[i]!))
    idle(() => next(i + 1))
  }
  setTimeout(() => idle(() => next(0)), 400)
}


/** Klockton: grundton med ostämda övertoner och lång efterklang. */
function bell(freq: number, start: number, dur = 0.9, gain = 0.12) {
  tone(freq, start, dur, { gain, attack: 0.003 })
  tone(freq * 2.76, start, dur * 0.45, { gain: gain * 0.35, attack: 0.002 })
  tone(freq * 5.4, start, dur * 0.2, { gain: gain * 0.18, attack: 0.002 })
}

/** Mjuk baston som ger tyngd åt längre sviter. */
function bass(freq: number, start: number, dur = 0.5, gain = 0.2) {
  tone(freq, start, dur, { gain, type: 'triangle', attack: 0.01, wet: 0.4 })
  tone(freq * 2, start, dur * 0.5, { gain: gain * 0.3 })
}

// Pentatonisk skala från C5: alla toner låter bra ihop, i vilken ordning som helst.
const PENTA = [0, 2, 4, 7, 9]
const note = (semi: number) => 523.25 * Math.pow(2, semi / 12)
/** Skalsteg nummer i, uppåt över oktaverna. */
const deg = (i: number) => note(PENTA[((i % 5) + 5) % 5]! + 12 * Math.floor(i / 5))

// Små melodier (i skalsteg räknat från grundtonen) som turas om, så att två rätt
// i rad aldrig låter likadant.
const MOTIFS = [
  [0, 2],
  [0, 3],
  [1, 3],
  [0, 2, 4],
  [2, 4],
  [0, 1, 3],
  [3, 1, 4],
  [0, 2, 3, 5],
  [4, 2, 5],
  [0, 4],
]
// Avslutningar vid var femte rätt, en ny för varje nivå.
const FLOURISH = [
  [0, 2, 4, 5],
  [5, 4, 2, 5, 7],
  [0, 2, 4, 5, 7, 9],
  [4, 5, 7, 5, 7, 9, 10],
]


export const fx = {
  /** Rätt svar. `n` är hur många rätt i rad det här var (1 för det första). Varje rätt i rad får
   *  en egen liten melodi, och ljudet växer med sviten: klockor, stämmor, bas och eko kommer till
   *  nivå för nivå. Var femte rätt avslutas med en löpning. I en lång svit stannar ljudet inte
   *  på den högsta nivån utan går i vågor (se streakTier), så att det fortsätter att förändras. */
  correct(n = 1) {
    syncLog.sound()
    const combo = Math.max(0, Math.floor(n) - 1)
    const tier = streakTier(combo)
    const root = (combo % 5) + tier
    const motif = MOTIFS[(combo * 3 + tier) % MOTIFS.length]!
    const step = tier >= 2 ? 0.07 : 0.085
    motif.forEach((d, i) => {
      const last = i === motif.length - 1
      const t = i * step
      mallet(deg(root + d), t, last ? 0.6 : 0.4, 0.3)
      if (tier >= 1 && last) bell(deg(root + d + 5), t + 0.02, 0.9, 0.09)
      if (tier >= 2) mallet(deg(root + d - 2), t, last ? 0.5 : 0.32, 0.14)
      if (tier >= 4) mallet(deg(root + d + 5), t + 0.16, 0.3, 0.07)
    })
    const end = (motif.length - 1) * step
    if (tier >= 3) bass(deg(root - 10), 0, 0.55, 0.2)
    sparkle(deg(root + motif[motif.length - 1]! + 10), end + 0.04, 2 + Math.min(tier, 3), 0.04)

    const fifth = combo > 0 && (combo + 1) % 5 === 0
    if (fifth) {
      const run = FLOURISH[Math.min(tier, FLOURISH.length - 1)]!
      run.forEach((d, i) => mallet(deg(root + d), end + 0.16 + i * 0.06, 0.45, 0.2))
      const top = end + 0.16 + run.length * 0.06
      ;[0, 2, 4].forEach((d) => bell(deg(root + d + 5), top, 1.2, 0.08))
      bass(deg(root - 10), top, 0.9, 0.18)
      sparkle(deg(root + 12), top + 0.05, 5, 0.06)
      noise(top - 0.05, 0.4, { from: 2500, to: 8000, gain: 0.03 })
    }
  },
  /** Fel svar – mjuk, dov och kort, så att det inte känns som ett straff. */
  wrong() {
    syncLog.sound()
    tone(233, 0, 0.2, { type: 'triangle', gain: 0.32, slideTo: 196 })
    tone(155, 0.13, 0.34, { type: 'triangle', gain: 0.3, slideTo: 123 })
    noise(0, 0.07, { from: 300, gain: 0.12, type: 'lowpass' })
  },
  /** 1.18 (L6): a wrong typed answer, letter by letter: a marimba note for every right letter in a rising run, a
   *  muted note for a wrong one, then a soft low note. Long answers get a faster run (see letters.ts). */
  letters(marks: boolean[]) {
    syncLog.sound()
    const step = noteStep(marks.length)
    let up = 0
    marks.forEach((ok, i) => {
      const t = i * step
      if (ok) mallet(deg(up++ % 15), t, 0.18, 0.13)
      else tone(196, t, 0.07, { type: 'triangle', gain: 0.16, slideTo: 160 })
    })
    const end = marks.length * step + 0.05
    tone(185, end, 0.22, { type: 'triangle', gain: 0.22, slideTo: 150 })
  },
  /** 1.18 (L8): a wrong drag – a soft thud at 150 Hz, 60 ms. Not the wrong-answer melody. */
  nudge() {
    syncLog.sound()
    tone(150, 0, 0.06, { type: 'sine', gain: 0.32, slideTo: 130 })
  },
  /** 1.18 (L7): a wooden click at 800 Hz, a step higher for each box (`i`). */
  click(i = 0) {
    tone(800 * Math.pow(2, i / 12), 0, 0.04, { type: 'triangle', gain: 0.22 })
    noise(0, 0.02, { from: 2000, gain: 0.05 })
  },
  /** 1.18 (L10): a word is saved – a short click and a tone a fifth up, 0.15 s. `unsave` is the same backwards. */
  save() {
    syncLog.sound()
    noise(0, 0.015, { from: 3000, gain: 0.07 })
    mallet(note(7), 0.03, 0.12, 0.16)
    mallet(note(14), 0.09, 0.2, 0.16)
  },
  unsave() {
    syncLog.sound()
    mallet(note(14), 0, 0.12, 0.12)
    mallet(note(7), 0.06, 0.2, 0.12)
    noise(0.13, 0.015, { from: 3000, gain: 0.05 })
  },
  /** 1.18 (L3): a freeze saved the streak – ice: two high bells (E and B, two octaves up) 60 ms apart and a thin bright hiss. */
  freeze() {
    syncLog.sound()
    bell(note(28), 0, 0.9, 0.07)
    bell(note(35), 0.06, 1.0, 0.06)
    noise(0, 0.4, { from: 6000, to: 9000, q: 1.2, gain: 0.018 })
  },
  /** 1.18 (L4): the chest – a wooden creak (low noise, falling, 0.25 s), a short silence, and six rising glitter notes. */
  chest() {
    syncLog.sound()
    noise(0, 0.25, { from: 420, to: 160, q: 4, gain: 0.09 })
    tone(140, 0, 0.25, { type: 'sawtooth', gain: 0.025, slideTo: 95 })
    ;[0, 2, 4, 7, 9, 12].forEach((d, i) => mallet(note(d + 12), 0.45 + i * 0.07, 0.4, 0.12))
    sparkle(note(31), 0.9, 4, 0.04)
  },
  /** 1.18 (L5): the trophy – three bells G, C, E rising over 0.8 s with a bass under the last. */
  trophy() {
    syncLog.sound()
    musicUntil = performance.now() + 2000
    bell(note(7), 0, 1.0, 0.12); mallet(note(7), 0, 0.5, 0.18)
    bell(note(12), 0.3, 1.0, 0.12); mallet(note(12), 0.3, 0.5, 0.18)
    bell(note(16), 0.6, 1.6, 0.13); mallet(note(16), 0.6, 0.9, 0.2)
    bass(note(-12), 0.6, 1.2, 0.22)
    sparkle(note(28), 0.75, 5, 0.05)
  },
  /** 1.18 (L9): the day's greeting – three pentatonic notes in a second, rising in the morning, falling and lower at night. */
  greeting(evening = false) {
    syncLog.sound()
    const notes = evening ? [4, 2, -3] : [0, 4, 9]
    notes.forEach((d, i) => mallet(note(d - (evening ? 5 : 0)), i * 0.3, i === 2 ? 0.8 : 0.45, 0.16))
  },
  /** Ett par hamnar rätt i dra-övningen. */
  pop(i = 0) {
    syncLog.sound()
    const f = deg(i + 2)
    tone(f, 0, 0.14, { gain: 0.26, slideTo: f * 1.5, attack: 0.003 })
    mallet(f * 1.5, 0.06, 0.3, 0.16)
  },
  /** Knapptryck. */
  tap() {
    syncLog.sound()
    tone(1400, 0, 0.035, { gain: 0.09, slideTo: 900, wet: 0 })
    noise(0, 0.012, { from: 3500, gain: 0.05 })
  },
  /** Nästa fråga glider in. */
  whoosh() {
    noise(0, 0.2, { from: 500, to: 2600, q: 0.9, gain: 0.05 })
  },
  /** Ny del av ordkortet visas. */
  reveal() {
    syncLog.sound()
    mallet(note(7), 0, 0.3, 0.14)
    noise(0, 0.12, { from: 900, to: 2400, gain: 0.03 })
  },
  /** Ett nytt ord presenteras. */
  newWord() {
    mallet(note(0), 0, 0.5, 0.18)
    mallet(note(7), 0.09, 0.5, 0.18)
    mallet(note(12), 0.18, 0.7, 0.18)
  },
  /** Passet är klart: ett harpsvep uppåt, tre ackord som stiger (C–F–G) med harpan
   *  rullande under, och ett stort slutackord med ett sista svep upp i diskanten. */
  complete() {
    musicUntil = performance.now() + 5200
    // Uppåtsvepet och den inledande figuren.
    HARP_GLISS.forEach((semi, i) => harp(note(semi), i * 0.034, 0.1 + i * 0.008))
    ;[0, 4, 7, 12].forEach((semi, i) => mallet(note(semi), 0.1 + i * 0.1, 0.5, 0.22))

    for (const c of CHORDS) {
      c.harp.forEach((semi, i) => harp(note(semi), c.at + i * 0.085, 0.2))
      c.mallets.forEach((semi) => mallet(note(semi), c.at, 0.9, 0.17))
      bell(note(c.bell), c.at, 1.3, 0.11)
      bass(note(c.bass), c.at, 0.7, 0.24)
      noise(c.at - 0.02, 0.22, { from: 3000, to: 7000, gain: 0.025 })
    }

    // Slutackordet.
    const t = FINALE_AT
    ;[0, 4, 7, 12, 16].forEach((semi) => mallet(note(semi), t, 1.8, 0.22))
    ;[12, 19, 24].forEach((semi) => bell(note(semi), t, 2.2, 0.1))
    bass(note(-24), t, 1.6, 0.28)
    bass(note(-36), t, 1.6, 0.18)
    HARP_FINALE.forEach((semi, i) => harp(note(semi), t + i * 0.045, 0.2))
    noise(t - 0.25, 0.3, { from: 800, to: 6000, gain: 0.04 })
    noise(t, 0.9, { from: 6000, to: 9000, gain: 0.035 })
    sparkle(note(24), t + 0.25, 6, 0.06)
    sparkle(note(31), t + 0.55, 6, 0.05)
    sparkle(note(36), t + 0.9, 5, 0.035)
    // Efterklang: harpan faller mjukt tillbaka.
    ;[24, 19, 16, 12, 7, 4, 0].forEach((semi, i) => harp(note(semi), t + 1.1 + i * 0.11, 0.09))
  },
}

// ---------------------------------------------------------------- Partiklar

interface Particle { x: number; y: number; vx: number; vy: number; s: number; r: number; vr: number; color: string; life: number; age: number; shape: 0 | 1 | 2; g: number }
let canvas: HTMLCanvasElement | null = null
let parts: Particle[] = []
let running = false
export const reduced = () => {
  if (typeof document === 'undefined') return true
  const html = document.documentElement.classList
  if (html.contains('reduce-motion')) return true
  if (html.contains('full-motion')) return false
  return typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches
}

/** Ritytans upplösning. Telefoner med tre bildpunkter per punkt får två: partiklarna är små och
 *  rör sig, så skillnaden syns inte, men ytan att rensa och rita varje bildruta blir mindre än hälften. */
const scale = () => Math.min(2, devicePixelRatio || 1)

function stage(): CanvasRenderingContext2D | null {
  if (!canvas) {
    canvas = document.createElement('canvas')
    canvas.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:100;display:none'
    document.body.appendChild(canvas)
  }
  const dpr = scale()
  const w = Math.round(innerWidth * dpr)
  const h = Math.round(innerHeight * dpr)
  if (canvas.width !== w || canvas.height !== h) {
    canvas.width = w
    canvas.height = h
  }
  return canvas.getContext('2d')
}

// En fyruddig stjärna med storleken 1, uträknad en gång.
const STAR = Array.from({ length: 8 }, (_, i) => {
  const rad = i % 2 ? 0.22 : 0.6
  return [Math.cos((i * Math.PI) / 4) * rad, Math.sin((i * Math.PI) / 4) * rad] as const
})

function loop(prev: number) {
  const c = stage()
  if (!c) return
  const dpr = scale()
  // Ytan ligger över hela skärmen. Den visas bara medan något ritas, så att webbläsaren
  // inte behöver lägga ett genomskinligt lager över allt annat resten av tiden.
  canvas!.style.display = 'block'
  const frame = (t: number) => {
    const dt = Math.min(40, t - prev) / 16.7
    prev = t
    c.setTransform(1, 0, 0, 1, 0, 0)
    c.clearRect(0, 0, canvas!.width, canvas!.height)
    // Döda partiklar tas bort på plats, utan att en ny lista skapas varje bildruta.
    let alive = 0
    for (let i = 0; i < parts.length; i++) {
      const p = parts[i]!
      if (p.age >= p.life) continue
      parts[alive++] = p
      p.age += dt * 16.7
      p.vy += p.g * dt
      p.vx *= Math.pow(0.985, dt)
      p.x += p.vx * dt
      p.y += p.vy * dt
      p.r += p.vr * dt
      const k = 1 - p.age / p.life
      const cos = Math.cos(p.r)
      const sin = Math.sin(p.r)
      c.setTransform(cos, sin, -sin, cos, p.x * dpr, p.y * dpr)
      c.globalAlpha = Math.max(0, Math.min(1, k * 1.6))
      c.fillStyle = p.color
      const s = p.s * dpr * (p.shape === 2 ? k : 1)
      if (p.shape === 0) c.fillRect(-s / 2, -s / 4, s, s / 2)
      else if (p.shape === 1) {
        c.beginPath()
        c.arc(0, 0, s / 2, 0, Math.PI * 2)
        c.fill()
      } else {
        c.beginPath()
        for (const [x, y] of STAR) c.lineTo(x * s, y * s)
        c.closePath()
        c.fill()
      }
    }
    parts.length = alive
    if (alive) requestAnimationFrame(frame)
    else {
      running = false
      c.setTransform(1, 0, 0, 1, 0, 0)
      c.clearRect(0, 0, canvas!.width, canvas!.height)
      canvas!.style.display = 'none'
    }
  }
  requestAnimationFrame(frame)
}

function emit(list: Particle[]) {
  if (reduced() || typeof document === 'undefined') return
  parts.push(...list)
  if (!running) {
    running = true
    loop(performance.now())
  }
}

const COLORS = ['#e5484d', '#f5a524', '#30a46c', '#3e63dd', '#8e4ec6', '#ffd60a']
const GOOD = ['#3fbf7c', '#8fe3b6', '#ffd60a', '#ffffff']

/** Liten gnistkaskad från ett element – används när ett svar är rätt. */
export function burst(el: Element | null | undefined, count = 14) {
  if (!el) return
  const lag = lagMs()
  if (lag > 0) return void setTimeout(() => burstNow(el, count), lag)
  burstNow(el, count)
}

function burstNow(el: Element, count: number) {
  if (!el.isConnected) return
  const r = el.getBoundingClientRect()
  const cx = r.left + r.width / 2
  const cy = r.top + r.height / 2
  emit(
    Array.from({ length: count }, (_, i): Particle => {
      const a = (i / count) * Math.PI * 2 + Math.random() * 0.4
      const v = 2.2 + Math.random() * 3.2
      return {
        x: cx + (Math.cos(a) * r.width) / 3,
        y: cy + (Math.sin(a) * r.height) / 3,
        vx: Math.cos(a) * v,
        vy: Math.sin(a) * v - 1.2,
        s: 7 + Math.random() * 7,
        r: Math.random() * Math.PI,
        vr: (Math.random() - 0.5) * 0.3,
        color: GOOD[i % GOOD.length]!,
        life: 520 + Math.random() * 280,
        age: 0,
        shape: i % 3 === 0 ? 1 : 2,
        g: 0.12,
      }
    }),
  )
}

/** Konfettiregn från båda sidor – används när passet är klart. */
export function confetti() {
  const make = (side: -1 | 1) =>
    Array.from({ length: 80 }, (): Particle => ({
      x: side < 0 ? 0 : innerWidth,
      y: innerHeight * 0.62,
      vx: -side * (4 + Math.random() * 9),
      vy: -(8 + Math.random() * 12),
      s: 6 + Math.random() * 7,
      r: Math.random() * Math.PI,
      vr: (Math.random() - 0.5) * 0.5,
      color: COLORS[Math.floor(Math.random() * COLORS.length)]!,
      life: 2200 + Math.random() * 900,
      age: 0,
      shape: Math.random() < 0.75 ? 0 : 1,
      g: 0.38,
    }))
  emit([...make(-1), ...make(1)])
}

/** Fyrverkeri: en rund smäll av gnistor på en plats på skärmen (0–1 i bredd och höjd). */
export function firework(x: number, y: number, palette: string[], count = 46, power = 1) {
  const cx = x * innerWidth
  const cy = y * innerHeight
  emit(
    Array.from({ length: count }, (_, i): Particle => {
      const a = (i / count) * Math.PI * 2 + Math.random() * 0.25
      const v = (3.5 + Math.random() * 5.5) * power
      return {
        x: cx,
        y: cy,
        vx: Math.cos(a) * v,
        vy: Math.sin(a) * v,
        s: 6 + Math.random() * 8,
        r: Math.random() * Math.PI,
        vr: (Math.random() - 0.5) * 0.3,
        color: palette[i % palette.length]!,
        life: 900 + Math.random() * 500,
        age: 0,
        shape: i % 2 ? 2 : 1,
        g: 0.09,
      }
    }),
  )
}

/** Långsamt fallande konfetti från överkanten. */
function rain(count = 70) {
  emit(
    Array.from({ length: count }, (): Particle => ({
      x: Math.random() * innerWidth,
      y: -20 - Math.random() * innerHeight * 0.5,
      vx: (Math.random() - 0.5) * 2,
      vy: 2 + Math.random() * 3,
      s: 6 + Math.random() * 7,
      r: Math.random() * Math.PI,
      vr: (Math.random() - 0.5) * 0.4,
      color: COLORS[Math.floor(Math.random() * COLORS.length)]!,
      life: 3200 + Math.random() * 1400,
      age: 0,
      shape: Math.random() < 0.7 ? 0 : 1,
      g: 0.03,
    })),
  )
}

/**
 * 1.16 (etapp 5, förslag 2A): Uraras hopp till nästa modul på stigen. Tiderna (sekunder) är scenens
 * tidslinje; ljudet läggs på ljudmotorns klocka och bilden väntar in ljudet (lagMs), som i firandet.
 */
export const HOP = { check: 0, fill: 0.36, crouch: 1.0, jump: 1.18, land: 1.66, end: 2.3 } as const

/** Ljudet till hoppet: bocken (två träklubbor), tre stigande toner medan vägen fylls, ett glid uppåt
 *  i hoppet, och en mjuk duns med tre ljusa toner och glitter när hon landar. */
function hopSound(o = 0) {
  syncLog.sound()
  musicUntil = performance.now() + 3200 + o * 1000
  // Bocken: en kvint, kort och varm.
  mallet(note(7), o + HOP.check, 0.32, 0.2)
  mallet(note(12), o + HOP.check + 0.085, 0.5, 0.22)
  // Vägen fylls: tre toner uppåt (C–E–G), var och en lite ljusare.
  ;[0, 4, 7].forEach((semi, i) => {
    mallet(note(semi), o + HOP.fill + i * 0.19, 0.4, 0.16 + i * 0.02)
    harp(note(semi + 12), o + HOP.fill + i * 0.19 + 0.03, 0.06)
  })
  noise(o + HOP.fill, 0.6, { from: 700, to: 2600, q: 0.8, gain: 0.02 })
  // Ansatsen och hoppet: ett kort tag nedåt, sedan ett glid uppåt med luft.
  tone(392, o + HOP.crouch, 0.16, { type: 'triangle', gain: 0.1, slideTo: 330 })
  tone(440, o + HOP.jump, 0.42, { gain: 0.15, slideTo: 1175, attack: 0.02 })
  tone(880, o + HOP.jump + 0.02, 0.4, { gain: 0.05, slideTo: 2350, attack: 0.03 })
  noise(o + HOP.jump, 0.4, { from: 900, to: 5200, q: 0.7, gain: 0.035 })
  // Landningen: en mjuk duns, tre ljusa toner (G–C–E) och glitter.
  bass(note(-17), o + HOP.land, 0.34, 0.26)
  noise(o + HOP.land, 0.08, { from: 220, gain: 0.14, type: 'lowpass' })
  ;[7, 12, 16].forEach((semi, i) => {
    mallet(note(semi), o + HOP.land + 0.05 + i * 0.075, i === 2 ? 0.8 : 0.45, 0.22)
    if (i === 2) bell(note(semi + 12), o + HOP.land + 0.05 + i * 0.075, 1.1, 0.07)
  })
  sparkle(note(28), o + HOP.land + 0.3, 4, 0.045)
}

/** Spelar hoppets ljud och returnerar hur många millisekunder bilden ska vänta för att gå i takt. */
/** 1.18 (del 1, A1 + L1): before the hop the finished module is stamped – the circle fills clockwise and the
 *  check is drawn. The hop starts HOP_STAMP seconds later. */
export const HOP_STAMP = 0.6

/** L1, the stamp: a dull thud at 110 Hz and a short rustle of paper. */
function stampSound() {
  tone(110, 0.38, 0.08, { type: 'sine', gain: 0.4, slideTo: 90 })
  noise(0.38, 0.09, { from: 1800, to: 4200, q: 0.6, gain: 0.05 })
}

export function hopScene(): number {
  syncLog.sound()
  stampSound()
  hopSound(HOP_STAMP)
  return lagMs()
}

/** Firandet när ett pass är klart: musiken, och fyrverkerier som smäller på ackorden. */
export function celebrate() {
  fx.complete()
  const lag = lagMs()
  const at = (seconds: number, run: () => void) => setTimeout(run, seconds * 1000 + lag)
  const GOLD = ['#ffd60a', '#ffe98a', '#ffffff', '#f5a524']
  const ROSE = ['#f0595e', '#ffb1b3', '#ffffff', '#ffd60a']
  const MINT = ['#3fbf7c', '#8fe3b6', '#ffffff', '#6ea8ff']
  at(HIT_TIMES[0]!, () => firework(0.5, 0.3, GOLD))
  at(HIT_TIMES[1]!, () => firework(0.2, 0.24, ROSE))
  at(HIT_TIMES[2]!, () => firework(0.8, 0.24, MINT))
  at(FINALE_AT, () => {
    firework(0.5, 0.3, [...GOLD, ...ROSE, ...MINT], 90, 1.5)
    confetti()
  })
  at(FINALE_AT + 0.35, () => rain())
  at(FINALE_AT + 0.6, () => {
    firework(0.15, 0.5, GOLD, 30, 0.8)
    firework(0.85, 0.5, GOLD, 30, 0.8)
  })
}

/** Fyrverkerier på skärmen för det 10:e, 20:e, 30:e … svaret i rad – fler och större för varje
 *  nivå, i takt med fanfaren. Returnerar hur många sekunder firandet pågår. */
export function streakFireworks(n: number) {
  const level = milestoneLevel(n)
  if (!level) return
  const lag = lagMs()
  const at = (seconds: number, run: () => void) => setTimeout(run, seconds * 1000 + lag)
  const GOLD = ['#ffd60a', '#ffe98a', '#ffffff', '#f5a524']
  const ROSE = ['#f0595e', '#ffb1b3', '#ffffff', '#ffd60a']
  const MINT = ['#3fbf7c', '#8fe3b6', '#ffffff', '#6ea8ff']
  const SKY = ['#6ea8ff', '#b7d2ff', '#ffffff', '#c58af0']
  const power = 1 + Math.min(level, 6) * 0.12
  // Löpningen vid var femte rätt når sin topp efter ungefär en halv sekund.
  const hit = 0.5
  at(hit, () => firework(0.5, 0.3, GOLD, 40 + level * 6, power))
  if (level >= 2) at(hit + 0.1, () => firework(0.22, 0.26, ROSE, 36, power))
  if (level >= 2) at(hit + 0.16, () => firework(0.78, 0.26, MINT, 36, power))
  if (level >= 3) at(hit + 0.3, () => confetti())
  if (level >= 4) at(hit + 0.4, () => firework(0.5, 0.18, SKY, 60, power * 1.2))
  if (level >= 5) {
    at(hit + 0.9, () => firework(0.3, 0.4, GOLD, 50, power))
    at(hit + 1.0, () => firework(0.7, 0.4, ROSE, 50, power))
    at(hit + 1.3, () => firework(0.5, 0.3, [...GOLD, ...ROSE, ...MINT, ...SKY], 110, power * 1.4))
  }
  if (level >= 10) at(hit + 1.6, () => rain(110))
}

