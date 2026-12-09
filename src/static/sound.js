/* =========================================================
   Sound for the home office, made live with the Web Audio API
   (no audio files, nothing to license):
   - six soft lo-fi tunes for the record player, one per track, each
     with its own instruments and beat (electric piano, guitar, a
     music-box carol with sleigh bells, a whistle, a muted synth,
     kalimba) and vinyl crackle
   - ambience outside the window: birdsong by day, crickets at night
   Browsers only allow sound after a click or key press, so nothing
   plays until the visitor turns sound on or drops the needle.
   script.js talks to this through window.RoomSound.
   ========================================================= */
(function () {
  const AC = window.AudioContext || window.webkitAudioContext;
  if (!AC) { window.RoomSound = null; return; }

  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const mtof = (m) => 440 * Math.pow(2, (m - 69) / 12);
  const rng = (seed) => () => {  // small seeded random, so each tune always plays the same way
    seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };

  /* ---------- The six tunes ----------
     Each has its own key (MIDI root), tempo, swing, four-bar chord loop, and a style that picks
     the instruments and the beat (see playStep). cut is how warm/dark the sound is, room the reverb. */
  const Q = { maj7: [0, 4, 7, 11], maj9: [0, 4, 7, 11, 14], m7: [0, 3, 7, 10], m9: [0, 3, 7, 10, 14], dom9: [0, 4, 10, 14], m11: [0, 3, 10, 14, 17] };
  const SONGS = [
    // 1 Morning coffee: electric piano, a lazy boom-bap beat, a little sine melody
    { style: 'coffee', root: 53, bpm: 72, swing: .18, cut: 1500, room: .32, seed: 11, prog: [[2, 'm9'], [7, 'dom9'], [0, 'maj9'], [9, 'm7']] },
    // 2 Window seat: a fingerpicked guitar, a bossa rim pattern and a breathy flute
    { style: 'window', root: 50, bpm: 84, swing: .06, cut: 2300, room: .3, seed: 23, prog: [[0, 'maj7'], [9, 'm9'], [5, 'maj9'], [4, 'm7']] },
    // 3 Deck the desk: the old carol Deck the Halls on a music box, sleigh bells, soft keys and a brushed beat
    { style: 'xmas', root: 53, bpm: 76, swing: .1, cut: 2100, room: .42, seed: 37,
      prog: [[0, 'maj7'], [9, 'm7'], [2, 'm9'], [0, 'maj9'], [0, 'maj7'], [9, 'm7'], [2, 'm9'], [0, 'maj9'],
             [7, 'dom9'], [0, 'maj9'], [2, 'dom9'], [7, 'maj7'], [0, 'maj7'], [9, 'm7'], [5, 'maj7'], [0, 'maj9']] },
    // 4 Golden hour: slow half-time beat, warm pads and a long gliding whistle
    { style: 'golden', root: 51, bpm: 58, swing: .15, cut: 1700, room: .6, seed: 41, prog: [[0, 'maj9'], [5, 'maj7'], [3, 'm11'], [7, 'm7']] },
    // 5 Late-night commit: minor key, busy bass, tight drums, a muted synth and keyboard clicks
    { style: 'night', root: 45, bpm: 86, swing: .2, cut: 1050, room: .24, seed: 59, prog: [[0, 'm9'], [5, 'm9'], [10, 'maj7'], [3, 'maj9']] },
    // 6 Watering the monstera: bouncy kalimba, claps, a shaker and water drops
    { style: 'monstera', root: 55, bpm: 94, swing: .1, cut: 2500, room: .28, seed: 67, prog: [[5, 'maj9'], [4, 'm7'], [2, 'm9'], [0, 'maj7']] },
  ];
  const PENTA = [0, 2, 4, 7, 9], MINOR = [0, 3, 5, 7, 10];
  // Deck the Halls (traditional, public domain), one note per entry: [start, pitch, length], counted in
  // eighth notes across the 16 bars, pitch in semitones above the key note (B below it is -1)
  const PHRASE = [[0, 7, 3], [3, 5, 1], [4, 4, 2], [6, 2, 2], [8, 0, 2], [10, 2, 2], [12, 4, 2], [14, 0, 2],
    [16, 2, 1], [17, 4, 1], [18, 5, 1], [19, 2, 1], [20, 4, 3], [23, 2, 1], [24, 0, 2], [26, -1, 2], [28, 0, 4]];
  const CAROL = new Map([
    ...PHRASE, ...PHRASE.map(([at, p, len]) => [at + 32, p, len]),
    [64, 2, 3], [67, 4, 1], [68, 5, 2], [70, 2, 2], [72, 4, 3], [75, 5, 1], [76, 7, 2], [78, 2, 2],
    [80, 4, 1], [81, 6, 1], [82, 7, 2], [84, 9, 1], [85, 11, 1], [86, 12, 2], [88, 11, 2], [90, 9, 2], [92, 7, 4],
    [96, 7, 3], [99, 5, 1], [100, 4, 2], [102, 2, 2], [104, 0, 2], [106, 2, 2], [108, 4, 2], [110, 0, 2],
    [112, 9, 1], [113, 9, 1], [114, 9, 1], [115, 9, 1], [116, 7, 3], [119, 5, 1], [120, 4, 2], [122, 2, 2], [124, 0, 4],
  ].map(([at, p, len]) => [at, [p, len]]));

  let ctx = null, master, music, amb, lofi, wet, noise, crackle, crackleGain, flutter, meter;
  let enabled = false, wantsMusic = false, song = SONGS[0], songIndex = 0;
  let step = 0, nextTime = 0, timer = null, rand = rng(1);
  let daytime = 0.35, birdTimer = null, cricketTimer = null;
  const listeners = new Set();
  const emit = () => listeners.forEach((fn) => fn());

  try { enabled = localStorage.getItem('sound') === 'on'; } catch (e) {}

  // the "sound" of a small warm room: a few seconds of fading, softened noise
  function roomImpulse(seconds) {
    const rate = ctx.sampleRate, len = Math.floor(rate * seconds);
    const buf = ctx.createBuffer(2, len, rate);
    for (let ch = 0; ch < 2; ch++) {
      const d = buf.getChannelData(ch);
      let smooth = 0;
      for (let i = 0; i < len; i++) {
        smooth += ((Math.random() * 2 - 1) - smooth) * .35;   // take the hiss off the tail
        d[i] = smooth * Math.pow(1 - i / len, 3.2) * (i < rate * .012 ? i / (rate * .012) : 1);
      }
    }
    return buf;
  }

  function setup() {
    if (ctx) return;
    ctx = new AC();
    const comp = ctx.createDynamicsCompressor();
    comp.threshold.value = -4; comp.ratio.value = 12; comp.knee.value = 4; comp.attack.value = .003; comp.release.value = .25;  // only a safety net: a squashing compressor (with its automatic make-up gain) made the beat pump
    master = ctx.createGain(); master.gain.value = 0;
    master.connect(comp).connect(ctx.destination);
    meter = ctx.createAnalyser(); meter.fftSize = 1024;
    comp.connect(meter);

    // music: everything goes through a warm low-pass, which is most of the lo-fi feel
    lofi = ctx.createBiquadFilter(); lofi.type = 'lowpass'; lofi.frequency.value = 1500; lofi.Q.value = .3;
    music = ctx.createGain(); music.gain.value = 0;
    music.connect(lofi).connect(master);
    // a soft room reverb under the music, so it blends instead of sounding dry and close
    const verb = ctx.createConvolver();
    verb.buffer = roomImpulse(2.6);
    wet = ctx.createGain(); wet.gain.value = .32;
    lofi.connect(verb).connect(wet).connect(master);
    amb = ctx.createGain(); amb.gain.value = .9;
    amb.connect(master);

    // a slow wobble in pitch, like a slightly warped record
    flutter = ctx.createOscillator(); flutter.frequency.value = .45;
    const depth = ctx.createGain(); depth.gain.value = 6;  // cents
    flutter.connect(depth); flutter.start();
    flutter.depth = depth;

    // white noise for drums and hiss
    noise = ctx.createBuffer(1, ctx.sampleRate * 2, ctx.sampleRate);
    const d = noise.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;

    // vinyl crackle: soft hiss with random little pops, looped
    const len = ctx.sampleRate * 4;
    crackle = ctx.createBuffer(1, len, ctx.sampleRate);
    const c = crackle.getChannelData(0);
    for (let i = 0; i < len; i++) c[i] = (Math.random() * 2 - 1) * .012;
    for (let k = 0; k < 45; k++) {
      const at = Math.floor(Math.random() * (len - 200)), amp = (Math.random() ** 3) * .25 + .03;
      for (let j = 0; j < 60; j++) c[at + j] += (Math.random() * 2 - 1) * amp * Math.exp(-j / 6);
    }
    crackleGain = ctx.createGain(); crackleGain.gain.value = 0;
    const hp = ctx.createBiquadFilter(); hp.type = 'bandpass'; hp.frequency.value = 2200; hp.Q.value = .5;
    crackleGain.connect(hp).connect(master);
    const src = ctx.createBufferSource(); src.buffer = crackle; src.loop = true; src.connect(crackleGain); src.start();
  }

  /* ---------- Instruments ---------- */
  function wobble(o) {  // share the record's slow pitch wobble, and let go of it when the note ends
    flutter.depth.connect(o.detune);
    o.onended = () => { try { flutter.depth.disconnect(o.detune); } catch (e) {} };
  }

  function env(g, t, peak, attack, decay, sustain, release, end) {
    // start silent right away: a gain node is at full volume until told otherwise, and the
    // oscillator may start a moment before the envelope does (the notes of a chord roll in)
    g.gain.value = 0.0001;
    g.gain.setValueAtTime(0.0001, ctx.currentTime);
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(peak, t + attack);
    g.gain.exponentialRampToValueAtTime(Math.max(peak * sustain, 0.0001), t + attack + decay);
    g.gain.setValueAtTime(Math.max(peak * sustain, 0.0001), end);
    g.gain.exponentialRampToValueAtTime(0.0001, end + release);
  }

  function keys(notes, t, dur, vel = 1) {  // electric-piano chord
    notes.forEach((m, n) => {
      const f = mtof(m);
      const g = ctx.createGain(); g.connect(music);
      env(g, t + n * .026, .04 * vel, .05, 1.8, .42, .9, t + dur);
      [['sine', 1, 1], ['sine', 2, .06]].forEach(([type, mul, lvl]) => {
        const o = ctx.createOscillator(); o.type = type; o.frequency.value = f * mul;
        o.detune.value = (Math.random() - .5) * 5;
        wobble(o);
        const og = ctx.createGain(); og.gain.value = lvl;
        o.connect(og).connect(g); o.start(t); o.stop(t + dur + .6);
      });
    });
  }

  function bass(m, t, dur) {
    const o = ctx.createOscillator(); o.type = 'sine'; o.frequency.value = mtof(m);
    const f = ctx.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 380;
    const g = ctx.createGain();
    env(g, t + .02, .14, .07, .4, .6, .25, t + dur);
    o.connect(f).connect(g).connect(music); o.start(t); o.stop(t + dur + .2);
  }

  function lead(m, t, dur) {
    const o = ctx.createOscillator(); o.type = 'sine'; o.frequency.value = mtof(m);
    wobble(o);
    const f = ctx.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 1400;
    const g = ctx.createGain();
    env(g, t, .04, .09, .6, .45, .5, t + dur);
    o.connect(f).connect(g).connect(music); o.start(t); o.stop(t + dur + .4);
  }

  function kick(t) {
    const o = ctx.createOscillator(); o.type = 'sine';
    o.frequency.setValueAtTime(82, t); o.frequency.exponentialRampToValueAtTime(40, t + .16);
    const g = ctx.createGain();
    g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.13, t + .012); g.gain.exponentialRampToValueAtTime(.001, t + .36);
    o.connect(g).connect(music); o.start(t); o.stop(t + .35);
  }

  function hiss(t, type, freq, q, peak, decay) {  // snare and hats are filtered noise
    const s = ctx.createBufferSource(); s.buffer = noise;
    const f = ctx.createBiquadFilter(); f.type = type; f.frequency.value = freq; f.Q.value = q;
    const g = ctx.createGain();
    g.gain.setValueAtTime(peak, t); g.gain.exponentialRampToValueAtTime(.0008, t + decay);
    s.connect(f).connect(g).connect(music); s.start(t, Math.random()); s.stop(t + decay + .02);
  }

  // a note that is struck and rings out: guitar, kalimba, music box
  function strike(g, t, peak, decay, attack = .006) {
    g.gain.value = 0.0001;
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(peak, t + attack);
    g.gain.exponentialRampToValueAtTime(0.0001, t + decay);
  }
  function partials(m, t, list, peak, decay, attack) {  // list: [type, frequency multiple, level]
    const g = ctx.createGain(); g.connect(music);
    strike(g, t, peak, decay, attack);
    list.forEach(([type, mul, lvl]) => {
      const o = ctx.createOscillator(); o.type = type; o.frequency.value = mtof(m) * mul;
      wobble(o);
      const og = ctx.createGain(); og.gain.value = lvl;
      o.connect(og).connect(g); o.start(t); o.stop(t + decay + .05);
    });
  }
  const guitar = (m, t, vel = 1) => partials(m, t, [['triangle', 1, 1], ['sine', 2, .3], ['sine', 3, .08]], .05 * vel, 1.1);
  const kalimba = (m, t, vel = 1) => partials(m, t, [['sine', 1, 1], ['sine', 4.2, .22]], .055 * vel, .55);
  const musicBox = (m, t, vel = 1) => partials(m, t, [['sine', 1, 1], ['sine', 2.76, .3], ['sine', 5.4, .08]], .045 * vel, 1.9);
  const softBell = (m, t, vel = 1) => partials(m, t, [['sine', 1, 1], ['sine', 2, .12]], .036 * vel, 3.2, .035);  // round and slow to fade

  function pad(notes, t, dur, vel = 1) {  // two slightly detuned soft saws per note, slow to swell
    const f = ctx.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 900; f.Q.value = .2;
    f.connect(music);
    notes.forEach((m) => {
      const g = ctx.createGain(); g.connect(f);
      env(g, t, .012 * vel, .9, 1, .85, 1.4, t + dur);
      [-7, 7].forEach((cents) => {
        const o = ctx.createOscillator(); o.type = 'sawtooth'; o.frequency.value = mtof(m); o.detune.value = cents;
        wobble(o);
        o.connect(g); o.start(t); o.stop(t + dur + 1.6);
      });
    });
  }

  function airy(m, t, dur, kind) {  // a flute (with breathy vibrato), a whistle (gliding up into the note) or a muted synth
    const o = ctx.createOscillator();
    o.type = kind === 'synth' ? 'sawtooth' : kind === 'flute' ? 'triangle' : 'sine';
    const f0 = mtof(m);
    if (kind === 'whistle') { o.frequency.setValueAtTime(f0 * .94, t); o.frequency.exponentialRampToValueAtTime(f0, t + .18); }
    else o.frequency.value = f0;
    const vib = ctx.createOscillator(), vd = ctx.createGain();
    vib.frequency.value = kind === 'synth' ? 4.2 : 5.2; vd.gain.value = kind === 'synth' ? 4 : 11;
    vib.connect(vd).connect(o.detune);
    const f = ctx.createBiquadFilter(); f.type = 'lowpass';
    f.frequency.value = kind === 'synth' ? 820 : 2200; f.Q.value = kind === 'synth' ? 3 : .5;
    const g = ctx.createGain();
    const peak = kind === 'synth' ? .045 : kind === 'flute' ? .05 : .04;
    env(g, t, peak, kind === 'synth' ? .02 : .14, .5, .6, .45, t + dur);
    o.connect(f).connect(g).connect(music);
    o.start(t); vib.start(t); o.stop(t + dur + .5); vib.stop(t + dur + .5);
  }

  function rim(t, vol = .05) {  // a woody click
    hiss(t, 'bandpass', 1900, 5, vol, .045);
    const o = ctx.createOscillator(); o.type = 'sine'; o.frequency.value = 820;
    const g = ctx.createGain(); strike(g, t, vol * .6, .04);
    o.connect(g).connect(music); o.start(t); o.stop(t + .06);
  }

  // little sounds from the room, outside the music's warm filter
  function click(t, vol) {  // one key on a keyboard
    const s2 = ctx.createBufferSource(); s2.buffer = noise;
    const f = ctx.createBiquadFilter(); f.type = 'highpass'; f.frequency.value = 2600;
    const g = ctx.createGain(); strike(g, t, vol, .03);
    s2.connect(f).connect(g).connect(master); s2.start(t, Math.random()); s2.stop(t + .05);
  }
  function drop(t, vol) {  // a water drop: a quick falling blip
    const o = ctx.createOscillator(); o.type = 'sine';
    const f0 = 1300 + Math.random() * 900;
    o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f0 * .45, t + .07);
    const g = ctx.createGain(); strike(g, t, vol, .09);
    o.connect(g).connect(master); o.start(t); o.stop(t + .12);
  }
  function jingle(t, vol) {  // a shake of sleigh bells: bright noise and a few metallic pings
    const s2 = ctx.createBufferSource(); s2.buffer = noise;
    const f = ctx.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 8200; f.Q.value = 1.2;
    const g = ctx.createGain(); strike(g, t, vol, .12, .004);
    s2.connect(f).connect(g).connect(master); s2.start(t, Math.random()); s2.stop(t + .15);
    [5300, 6650, 7900].forEach((hz, k) => {
      const o = ctx.createOscillator(); o.type = 'sine'; o.frequency.value = hz * (1 + (Math.random() - .5) * .02);
      const og = ctx.createGain(); strike(og, t + k * .008, vol * .22, .09, .002);
      o.connect(og).connect(master); o.start(t); o.stop(t + .14);
    });
  }

  /* ---------- The beat: eighth-note steps, swung, scheduled a little ahead ---------- */
  function playStep(s, t) {
    const beat = 60 / song.bpm, half = beat / 4, bar = Math.floor(s / 8) % song.prog.length, pos = s % 8;
    const [deg, quality] = song.prog[bar];
    const root = song.root + deg;
    const chord = Q[quality].map((iv) => root + iv + (root + iv > 72 ? -12 : 0)).sort((x, y) => x - y);
    const low = root - 12 - (root - 12 > 47 ? 12 : 0);
    const tune = (scale, octave = 24) => song.root + octave + scale[Math.floor(rand() * scale.length)] + (rand() < .25 ? 12 : 0);

    switch (song.style) {
      case 'coffee':  // the original: Rhodes, boom-bap, shaker
        if (pos === 0) { keys(chord, t, beat * 2.6); bass(low, t, beat * 1.4); }
        if (pos === 5 && rand() < .55) keys(chord.slice(1), t, beat * .9, .7);
        if (pos === 4) bass(low + (rand() < .3 ? 7 : 0), t, beat * .9);
        if (pos === 0 || (pos === 5 && rand() < .6)) kick(t);
        if (pos === 2 || pos === 6) hiss(t + .015, 'bandpass', 1300, .5, .055, .32);
        if (pos % 2 === 0) hiss(t, 'bandpass', 5200, .7, .012, .07);
        if (pos % 2 === 0 && rand() < .32) lead(tune(PENTA), t, beat * (rand() < .5 ? .9 : 1.8));
        break;

      case 'window': {  // fingerpicked guitar rolling through the chord, bossa rims, flute
        const pick = [0, 2, 1, 3, 2, 1, 3, 2][pos] % chord.length;
        guitar(pos === 0 ? chord[pick] : chord[pick] + 12 - (chord[pick] + 12 > 79 ? 12 : 0), t, pos === 0 ? 1 : .65);
        if (pos === 0) guitar(low + 12, t, .9);
        if (pos === 0 || pos === 4) bass(low, t, beat * .9);
        if (pos === 3) bass(low + 7, t, beat * .5);
        if (pos === 0 || (pos === 3 && rand() < .7)) kick(t);
        if (pos === 2 || pos === 5 || (pos === 7 && rand() < .5)) rim(t, .04);
        hiss(t, 'bandpass', 6000, .8, .008, .05);
        if ((pos === 0 || pos === 4) && rand() < .45) airy(tune(PENTA), t, beat * (rand() < .5 ? 1.5 : 3), 'flute');
        break;
      }

      case 'xmas': {  // the carol on a music box over soft keys, sleigh bells and a brushed beat
        const note = CAROL.get(s % (8 * song.prog.length));
        if (note) {
          const [p, len] = note, m = song.root + 24 + p;
          musicBox(m, t, len >= 3 ? 1 : .85);
          if (len >= 3) softBell(m + 12, t, .3);  // a little shimmer on the long notes
        }
        if (pos === 0) { keys(chord, t, beat * 3.6, .5); pad(chord, t, beat * 3.9, .4); }
        if (pos === 0 || pos === 4) bass(low + (pos === 4 ? 7 : 0), t, beat * 1.4);
        if (pos === 0 || pos === 4) kick(t);
        if (pos === 2 || pos === 6) hiss(t + .01, 'bandpass', 2400, .4, .03, .22);
        jingle(t, pos % 2 ? .007 : .012);
        if (pos === 6) { jingle(t + half * .5, .006); jingle(t + half, .008); }
        break;
      }

      case 'golden':  // slow half-time, pad and soft keys together, a long whistle
        if (pos === 0) { pad(chord, t, beat * 3.9, .8); keys(chord, t + .04, beat * 3, .55); bass(low, t, beat * 2.6); }
        if (pos === 6 && rand() < .5) bass(low + 7, t, beat * .9);
        if (pos === 0 || (pos === 7 && rand() < .4)) kick(t);
        if (pos === 4) hiss(t + .02, 'bandpass', 1200, .5, .05, .45);
        if (pos % 2 === 1) hiss(t, 'bandpass', 4800, .7, .007, .08);
        if ((pos === 0 || pos === 4) && rand() < .5) airy(tune(PENTA), t, beat * (rand() < .5 ? 2 : 3), 'whistle');
        break;

      case 'night': {  // minor and busy: walking bass, tight drums, short stabs, keyboard clicks
        if (pos === 0) keys(chord, t, beat * .7, .9);
        if ((pos === 3 || pos === 6) && rand() < .7) keys(chord.slice(1), t, beat * .4, .7);
        const walk = [0, null, 12, 7, 0, null, 10, 7][pos];
        if (walk !== null) bass(low + walk, t, beat * .45);
        if (pos === 0 || pos === 5 || (pos === 3 && rand() < .6)) kick(t);
        if (pos === 2 || pos === 6) hiss(t, 'bandpass', 1800, .9, .06, .17);
        hiss(t, 'highpass', 7000, .7, pos % 2 ? .016 : .008, pos === 7 ? .16 : .045);
        if (pos % 2 === 0 && rand() < .3) airy(tune(MINOR), t, beat * (rand() < .5 ? .7 : 1.4), 'synth');
        if (rand() < .3) { const n = 1 + Math.floor(rand() * 4); for (let k = 0; k < n; k++) click(t + k * (.06 + rand() * .05), .012); }
        break;
      }

      case 'monstera':  // bouncy kalimba, claps, a shaker on every step, water drops
        kalimba(chord[[0, 2, 1, 3, 2, 1, 3, 2][pos] % chord.length] + 12, t, pos % 2 ? .6 : .9);
        if (pos % 2 === 1 && rand() < .4) kalimba(chord[(pos + 1) % chord.length] + 12, t + half, .45);
        if (pos === 0) keys(chord, t, beat * 1.6, .45);
        if (pos === 0 || pos === 3 || pos === 4) bass(low + (pos === 3 ? 7 : 0), t, beat * .5);
        if (pos === 0 || pos === 4) kick(t);
        if (pos === 2 || pos === 6) { hiss(t, 'bandpass', 1500, .7, .05, .12); hiss(t + .012, 'bandpass', 1700, .7, .04, .1); }
        hiss(t, 'bandpass', 6200, .8, pos % 2 ? .014 : .009, .05);
        if (pos % 2 === 0 && rand() < .35) musicBox(tune(PENTA, 36), t, .6);
        if (rand() < .07) drop(t + rand() * beat / 2, .02);
        break;
    }
  }

  function scheduler() {
    const eighth = 60 / song.bpm / 2;
    while (nextTime < ctx.currentTime + .25) {
      const swing = step % 2 ? eighth * song.swing : 0;
      playStep(step, nextTime + swing);
      nextTime += eighth;
      step++;
      if (step % (8 * song.prog.length) === 0) rand = rng(song.seed + step);  // each loop varies a touch
    }
  }

  function startMusic() {
    if (!ctx || timer) return;
    step = 0; rand = rng(song.seed);
    nextTime = ctx.currentTime + .08;
    music.gain.cancelScheduledValues(ctx.currentTime);
    crackleGain.gain.cancelScheduledValues(ctx.currentTime);
    music.gain.setTargetAtTime(1, ctx.currentTime, .25);
    lofi.frequency.setTargetAtTime(song.cut, ctx.currentTime, .1);  // each tune has its own warmth and room
    wet.gain.setTargetAtTime(song.room, ctx.currentTime, .1);
    crackleGain.gain.setTargetAtTime(.16, ctx.currentTime, .3);
    timer = setInterval(scheduler, 25);
    scheduler();
  }

  function stopMusic() {
    if (!ctx) return;
    clearInterval(timer); timer = null;
    music.gain.setTargetAtTime(0, ctx.currentTime, .12);
    crackleGain.gain.setTargetAtTime(0, ctx.currentTime, .2);
  }

  /* ---------- Outside: birds by day, crickets at night ---------- */
  const dayLevel = () => clamp(1 - (daytime - .72) / .14) * (daytime < .25 ? 1.2 : 1);
  const nightLevel = () => clamp((daytime - .8) / .12);

  function chirp(t, f0, f1, dur, vol, pan) {
    const o = ctx.createOscillator(); o.type = 'sine';
    o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dur);
    const g = ctx.createGain();
    g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + dur * .25); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
    const p = ctx.createStereoPanner ? ctx.createStereoPanner() : null;
    if (p) { p.pan.value = pan; o.connect(g).connect(p).connect(amb); } else o.connect(g).connect(amb);
    o.start(t); o.stop(t + dur + .02);
  }

  function birdSong() {
    const lvl = dayLevel();
    if (enabled && ctx && lvl > .05) {
      const t = ctx.currentTime + .05, pan = Math.random() * 1.2 - .6, base = 2600 + Math.random() * 1800;
      const kind = Math.floor(Math.random() * 3), notes = 2 + Math.floor(Math.random() * 5);
      for (let i = 0; i < notes; i++) {
        const at = t + i * (kind === 2 ? .09 : .14) + Math.random() * .03;
        if (kind === 0) chirp(at, base * 1.25, base * .8, .08, .13 * lvl, pan);        // falling tweets
        else if (kind === 1) chirp(at, base * .85, base * 1.3, .1, .11 * lvl, pan);     // rising whistles
        else chirp(at, base * 1.4, base * 1.1, .05, .09 * lvl, pan);                   // quick trill
      }
    }
    birdTimer = setTimeout(birdSong, 1800 + Math.random() * 4200);
  }

  function crickets() {
    const lvl = nightLevel();
    if (enabled && ctx && lvl > .05) {
      [[4400, -.4, 0], [4750, .45, .42]].forEach(([f, pan, off]) => {
        if (Math.random() < .2) return;  // they don't always answer
        for (let i = 0; i < 3; i++) chirp(ctx.currentTime + .05 + off + i * .045, f, f * .98, .03, .07 * lvl, pan);
      });
    }
    cricketTimer = setTimeout(crickets, 850 + Math.random() * 500);
  }

  /* ---------- Turning things on and off ---------- */
  function wake() {
    setup();
    if (ctx.state === 'suspended') ctx.resume();
    master.gain.cancelScheduledValues(ctx.currentTime);
    master.gain.setTargetAtTime(enabled ? .95 : 0, ctx.currentTime, .2);
    if (enabled && wantsMusic) startMusic(); else stopMusic();
    if (!birdTimer) birdSong();
    if (!cricketTimer) crickets();
  }

  function save() { try { localStorage.setItem('sound', enabled ? 'on' : 'off'); } catch (e) {} }

  // if sound was left on last visit, start as soon as the visitor touches the page
  if (enabled) {
    const first = () => { wake(); removeEventListener('pointerdown', first); removeEventListener('keydown', first); };
    addEventListener('pointerdown', first); addEventListener('keydown', first);
  }

  window.RoomSound = {
    get enabled() { return enabled; },
    get playing() { return wantsMusic; },
    setEnabled(on) { enabled = !!on; save(); wake(); emit(); },
    toggle() { this.setEnabled(!enabled); return enabled; },
    playMusic(i) {
      if (typeof i === 'number' && SONGS[i % SONGS.length] !== song) {
        stopMusic(); songIndex = i % SONGS.length; song = SONGS[songIndex];
      }
      wantsMusic = true;
      if (!enabled) { enabled = true; save(); }
      wake(); emit();
    },
    pauseMusic() { wantsMusic = false; stopMusic(); emit(); },
    // watering the plant: a soft pour, then a few drops landing in the soil
    water() {
      if (!enabled || !ctx) return;
      const t = ctx.currentTime + .75;
      const src = ctx.createBufferSource(); src.buffer = noise;
      const bp = ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.Q.value = .9;
      bp.frequency.setValueAtTime(700, t); bp.frequency.linearRampToValueAtTime(1100, t + 1.1);
      const g = ctx.createGain();
      g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.07, t + .15);
      g.gain.setValueAtTime(.07, t + .9); g.gain.exponentialRampToValueAtTime(.0001, t + 1.3);
      src.connect(bp).connect(g).connect(amb); src.start(t); src.stop(t + 1.4);
      for (let i = 0; i < 5; i++) chirp(t + .15 + i * .22 + Math.random() * .06, 700 + Math.random() * 300, 1500 + Math.random() * 500, .07, .05, .35);
    },
    setDaytime(t) { daytime = t; },
    // how loud it is right now, 0 to 1 (handy for anything that wants to move with the music)
    level() {
      if (!meter) return 0;
      const a = new Float32Array(meter.fftSize); meter.getFloatTimeDomainData(a);
      return Math.sqrt(a.reduce((sum, v) => sum + v * v, 0) / a.length);
    },
    get state() { return ctx ? ctx.state : 'not started'; },
    onChange(fn) { listeners.add(fn); },
  };
})();
