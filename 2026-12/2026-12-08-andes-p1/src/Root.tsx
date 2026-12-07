import React from 'react';
import {AbsoluteFill, Audio, Composition, Img, interpolate, spring, staticFile, useCurrentFrame, Easing} from 'remotion';
import TIMING from './timing.json';
import WORDS from './words.json';

// ---------------------------------------------------------------- guia visual (Raio-X Andes)
const FPS = 30, W = 1080, H = 1920, SAFE = 150;
const ICE = '#EEF3F7', NAVY = '#0B1D2E', STEEL = '#4A7FA6', RED = '#E0403A';
const PART = 1;
const fontFace = `
@font-face{font-family:'ID';font-weight:900;src:url(${staticFile('InterDisplay-Black.otf')})}
@font-face{font-family:'ID';font-weight:700;src:url(${staticFile('InterDisplay-Bold.otf')})}
@font-face{font-family:'ID';font-weight:600;src:url(${staticFile('InterDisplay-SemiBold.otf')})}`;

const SC: number[] = (TIMING as any).scenes.map((s: number[]) => s[0]);
const TOTAL: number = (TIMING as any).total;
const FOL: number[] = (TIMING as any).follow;
const WD = WORDS as [string, number, number][][];
const [s1, s2, s3, s4, s5, s6, s7, s8, s9] = SC;
const SLIDE0 = s3 + 4.5;
const wt = (sc: number, w: string, k = 0) => WD[sc - 1].filter((x) => x[0].replace(/[.,:!?…]/g, '').toLowerCase() === w.toLowerCase())[k][1];
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const ramp = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], clamp);

// céu por cena (atrás do 3D, que vem com fundo transparente)
type Sky = [string, string];
const SKY: [number, Sky][] = [
  [0, ['#050d18', '#16283d']], [s2, ['#4f7aa6', '#c9d9e8']], [s4, ['#040b14', '#122338']],
  [s5, ['#5b84ad', '#d6e2ec']], [s6, ['#6d8fb2', '#cfdbe6']], [s7, ['#030912', '#0f1f33']],
  [s8, ['#24324d', '#b9a4a0']], [s9, ['#2b3b58', '#c4b3ad']],
];
const skyAt = (t: number) => { let s = SKY[0][1]; for (const [a, c] of SKY) if (t >= a) s = c; return s; };

const Snow: React.FC<{t: number; amount: number; speed?: number; size?: number}> = ({t, amount, speed = 1, size = 1}) => {
  if (amount <= 0) return null;
  const flakes = [];
  for (let i = 0; i < 110; i++) {
    const r1 = Math.sin(i * 12.9898) * 43758.5453; const a = r1 - Math.floor(r1);
    const r2 = Math.sin(i * 78.233) * 12345.678; const b = r2 - Math.floor(r2);
    const depth = 0.4 + 0.6 * ((i * 37) % 100) / 100;
    const y = ((b * (H + 200) + t * 120 * speed * depth) % (H + 200)) - 100;
    const x = (a * W + Math.sin(t * 0.9 + i) * 30 * depth + t * 25 * depth) % W;
    const s = (3 + 6 * depth) * size;
    flakes.push(<div key={i} style={{position: 'absolute', left: x, top: y, width: s, height: s, borderRadius: s, background: 'white', opacity: amount * (0.35 + 0.5 * depth), filter: depth < 0.6 ? 'blur(1px)' : undefined}} />);
  }
  return <AbsoluteFill>{flakes}</AbsoluteFill>;
};

const Fog: React.FC<{amount: number; t: number; tint?: string}> = ({amount, t, tint = '255,255,255'}) => {
  if (amount <= 0) return null;
  const blobs = [];
  for (let i = 0; i < 9; i++) {
    const x = ((i * 233 + t * (40 + i * 9)) % (W + 900)) - 450; const y = 200 + ((i * 397) % 1500);
    blobs.push(<div key={i} style={{position: 'absolute', left: x, top: y, width: 700, height: 360, borderRadius: '50%', background: `rgba(${tint},${0.55 * amount})`, filter: 'blur(60px)'}} />);
  }
  return <AbsoluteFill>{blobs}<AbsoluteFill style={{background: `rgba(${tint},${0.35 * amount})`}} /></AbsoluteFill>;
};

// ---------------------------------------------------------------- legenda palavra a palavra
type G = {words: [string, number, number][]; start: number; end: number};
const GROUPS: G[] = [];
WD.forEach((sc, si) => {
  if (si === 0) return; // a pergunta de abertura já aparece grande
  let cur: [string, number, number][] = [];
  sc.forEach((w) => {
    cur.push(w);
    const txt = cur.map((x) => x[0]).join(' ');
    if (cur.length >= 4 || /[.,:!?…]$/.test(w[0]) || txt.length > 20) { GROUPS.push({words: cur, start: cur[0][1], end: cur[cur.length - 1][2]}); cur = []; }
  });
  if (cur.length) GROUPS.push({words: cur, start: cur[0][1], end: cur[cur.length - 1][2]});
});
GROUPS.forEach((g, i) => { const n = GROUPS[i + 1]; g.end = n && n.start - g.end < 0.6 ? n.start : g.end + 0.3; });

const Caption: React.FC<{t: number}> = ({t}) => {
  const g = GROUPS.find((x) => t >= x.start - 0.02 && t < x.end);
  if (!g) return null;
  const pop = interpolate(t, [g.start - 0.02, g.start + 0.1], [0.92, 1], clamp);
  return (
    <div style={{position: 'absolute', left: 60, right: 60, bottom: SAFE + 120, textAlign: 'center', transform: `scale(${pop})`}}>
      {g.words.map(([w, a, b], i) => {
        const on = t >= a && t < b + 0.06;
        return (
          <span key={i} style={{display: 'inline-block', margin: '6px 8px', padding: '4px 14px', borderRadius: 14,
            fontFamily: 'ID', fontWeight: 700, fontSize: 64, lineHeight: 1.15,
            color: on ? '#ffffff' : 'rgba(238,243,247,0.78)', background: on ? STEEL : 'rgba(11,29,46,0.55)',
            textShadow: '0 2px 10px rgba(0,0,0,0.45)'}}>{w}</span>
        );
      })}
    </div>
  );
};

// ---------------------------------------------------------------- contador de dias
const dayAt = (t: number): [number, boolean] | null => {
  if (t < s3 + 9.6 || t >= s8) return null;
  if (t < s4) return [1, false];
  if (t < s5) return [Math.round(interpolate(t, [s4 + 1, s5 - 0.5], [1, 9], clamp)), false];
  if (t < s6) return [Math.round(interpolate(t, [s5 + 0.5, s6 - 0.5], [9, 10], clamp)), false];
  if (t < s7) return [11, true];
  return [17, true];
};
const Counter: React.FC<{t: number}> = ({t}) => {
  const d = dayAt(t); if (!d) return null;
  const [n, red] = d;
  const a = ramp(t, s3 + 9.6, s3 + 10.0);
  return (
    <div style={{position: 'absolute', left: 60, top: SAFE + 110, opacity: a, fontFamily: 'ID', fontWeight: 900, fontSize: 72, color: ICE, letterSpacing: 2, textShadow: '0 3px 14px rgba(0,0,0,0.5)'}}>
      DIA <span style={{color: red ? RED : STEEL}}>{n}</span>
    </div>
  );
};

const Tag: React.FC = () => (
  <>
    <div style={{position: 'absolute', left: 60, top: SAFE, display: 'flex', alignItems: 'center', gap: 14, padding: '12px 22px', borderRadius: 14,
      background: 'rgba(11,29,46,0.78)', border: `2px solid ${STEEL}`, fontFamily: 'ID', fontWeight: 700, fontSize: 36, color: ICE, letterSpacing: 2}}>
      RAIO-X · ANDES 1972 · <span style={{color: STEEL}}>PARTE {PART}</span>
    </div>
    <Img src={staticFile('logo.png')} style={{position: 'absolute', right: 60, top: SAFE - 6, height: 88, borderRadius: 16}} />
  </>
);

const Alert: React.FC<{t: number; at: number; until: number; text: string}> = ({t, at, until, text}) => {
  if (t < at || t >= until) return null;
  const s = spring({frame: Math.round((t - at) * FPS), fps: FPS, config: {damping: 9, stiffness: 220}});
  const blink = 0.85 + 0.15 * Math.sin((t - at) * 9);
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 640, textAlign: 'center', transform: `scale(${0.6 + 0.4 * s})`, opacity: Math.min(1, s * 1.3)}}>
      <span style={{display: 'inline-block', padding: '22px 40px', borderRadius: 18, background: RED, color: 'white', fontFamily: 'ID', fontWeight: 900, fontSize: 92, letterSpacing: 1, opacity: blink, boxShadow: '0 10px 40px rgba(224,64,58,0.45)'}}>
        ⚠ {text}
      </span>
    </div>
  );
};

// ---------------------------------------------------------------- telas
const Question: React.FC<{t: number}> = ({t}) => {
  if (t >= FOL[0]) return null;
  const a = 1;
  const z = interpolate(t, [0, FOL[0]], [1.06, 1], clamp);
  return (
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(5,13,24,0.15) 0%, rgba(5,13,24,0.15) 45%, rgba(5,13,24,0.85) 100%)'}}>
      <div style={{position: 'absolute', left: 70, right: 70, top: 1190, opacity: a, transform: `scale(${z})`, transformOrigin: 'left top'}}>
        <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 104, lineHeight: 1.02, color: ICE, letterSpacing: -1}}>
          E se o <span style={{color: STEEL}}>rádio</span> dissesse que pararam de <span style={{color: RED}}>procurar você?</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Follow: React.FC<{t: number}> = ({t}) => {
  const [a, d] = FOL; if (t < a || t >= a + d) return null;
  const s = spring({frame: Math.round((t - a) * FPS), fps: FPS, config: {damping: 12, stiffness: 200}});
  return (
    <AbsoluteFill style={{background: NAVY, justifyContent: 'center', alignItems: 'center'}}>
      <Img src={staticFile('logo.png')} style={{height: 190, borderRadius: 36, transform: `scale(${0.7 + 0.3 * s})`}} />
      <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 96, color: ICE, marginTop: 50}}>Já segue o perfil?</div>
      <div style={{marginTop: 34, padding: '18px 60px', borderRadius: 18, background: STEEL, fontFamily: 'ID', fontWeight: 700, fontSize: 52, color: 'white', transform: `scale(${0.85 + 0.15 * s})`}}>Seguir</div>
    </AbsoluteFill>
  );
};

// mapa da rota (esquemático, lon/lat equirretangular)
const MAP = {lon0: -72.2, lon1: -54.5, lat0: -30.8, lat1: -37.2, x: 60, y: 420, w: 960, h: 470};
const P = (lon: number, lat: number) => [MAP.x + (lon - MAP.lon0) / (MAP.lon1 - MAP.lon0) * MAP.w, MAP.y + (lat - MAP.lat0) / (MAP.lat1 - MAP.lat0) * MAP.h];
const CITIES: [string, number, number][] = [['Montevidéu', -56.19, -34.9], ['Mendoza', -68.83, -32.89], ['Santiago', -70.67, -33.45]];
const CRASH = [-70.29, -34.76];
const RouteMap: React.FC<{t: number}> = ({t}) => {
  const a0 = s2 - 0.1, a1 = wt(2, 'pessoas') + 1.4;
  if (t < a0 || t >= a1 + 0.4) return null;
  const op = Math.min(ramp(t, a0, a0 + 0.3), 1 - ramp(t, a1, a1 + 0.4));
  const draw = ramp(t, s2 + 0.4, s2 + 5.0);
  const pts = [P(-56.19, -34.9), P(-68.83, -32.89), P(-70.67, -33.45)];
  const L1 = Math.hypot(pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]); const L2 = Math.hypot(pts[2][0] - pts[1][0], pts[2][1] - pts[1][1]);
  const path = `M${pts[0][0]},${pts[0][1]} L${pts[1][0]},${pts[1][1]} L${pts[2][0]},${pts[2][1]}`;
  const peaks = [];
  for (let k = 0; k < 18; k++) {
    const lat = -31.2 - k * 0.33; const lon = -70.2 + Math.sin(k * 1.7) * 0.25;
    const [px, py] = P(lon, lat); const s = 16 + (k % 3) * 6;
    peaks.push(<polygon key={k} points={`${px - s},${py + s * 0.7} ${px},${py - s} ${px + s},${py + s * 0.7}`} fill="#8aa3ba" stroke="#dbe6ef" strokeWidth={2} opacity={0.9} />);
  }
  const n45 = t >= wt(2, '45');
  const crashOn = t >= wt(2, 'chile') - 0.2;
  const [cx, cy] = P(CRASH[0], CRASH[1]);
  return (
    <AbsoluteFill style={{opacity: op}}>
      <div style={{position: 'absolute', left: 30, top: 380, width: 1020, height: 560, borderRadius: 30, background: 'rgba(11,29,46,0.86)', border: `2px solid ${STEEL}`}} />
      <svg width={W} height={H} style={{position: 'absolute'}}>
        {peaks}
        <text x={P(-71.9, -35.9)[0]} y={P(-71.9, -35.9)[1]} fill={ICE} opacity={0.6} fontFamily="ID" fontWeight={700} fontSize={30}>CHILE</text>
        <text x={P(-66.5, -35.6)[0]} y={P(-66.5, -35.6)[1]} fill={ICE} opacity={0.6} fontFamily="ID" fontWeight={700} fontSize={30}>ARGENTINA</text>
        <text x={P(-57.6, -32.6)[0]} y={P(-57.6, -32.6)[1]} fill={ICE} opacity={0.6} fontFamily="ID" fontWeight={700} fontSize={30}>URUGUAI</text>
        <path d={path} fill="none" stroke="white" strokeWidth={6} strokeDasharray="18 14" strokeDashoffset={0}
          style={{clipPath: `inset(0 ${100 - draw * 100}% 0 0)`}} />
        {CITIES.map(([n, lo, la], i) => { const [x, y] = P(lo, la); return (
          <g key={n}><circle cx={x} cy={y} r={12} fill={ICE} />
            <text x={x + (i === 0 ? -20 : 18)} y={y + (i === 2 ? 46 : -22)} textAnchor={i === 0 ? 'end' : 'start'} fill={ICE} fontFamily="ID" fontWeight={700} fontSize={36}>{n}</text></g>); })}
        {crashOn ? <g><circle cx={cx} cy={cy} r={16 + 6 * Math.sin(t * 6)} fill="none" stroke={RED} strokeWidth={5} /><text x={cx + 24} y={cy + 52} fill={RED} fontFamily="ID" fontWeight={900} fontSize={34}>?</text></g> : null}
        <text x={90} y={450} fill={STEEL} fontFamily="ID" fontWeight={700} fontSize={32} letterSpacing={4}>12–13 OUT 1972 · ROTA DO VOO 571</text>
      </svg>
      {n45 ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: 990, textAlign: 'center'}}>
          <span style={{display: 'inline-block', padding: '16px 34px', borderRadius: 18, background: ICE, color: NAVY, fontFamily: 'ID', fontWeight: 900, fontSize: 84,
            transform: `scale(${spring({frame: Math.round((t - wt(2, '45')) * FPS), fps: FPS, config: {damping: 10, stiffness: 200}})})`}}>45 A BORDO</span>
        </div>) : null}
    </AbsoluteFill>
  );
};

const Continue: React.FC<{t: number}> = ({t}) => {
  const a = wt(9, 'Continua') - 0.1; if (t < a) return null;
  const s = spring({frame: Math.round((t - a) * FPS), fps: FPS, config: {damping: 13, stiffness: 160}});
  return (
    <AbsoluteFill style={{background: `rgba(11,29,46,${0.7 * s})`, justifyContent: 'center', alignItems: 'center'}}>
      <div style={{fontFamily: 'ID', fontWeight: 700, fontSize: 52, color: ICE, letterSpacing: 10, opacity: s}}>CONTINUA NA</div>
      <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 190, color: ICE, lineHeight: 1, transform: `scale(${0.75 + 0.25 * s})`}}>PARTE <span style={{color: STEEL}}>2</span></div>
      <div style={{width: 420 * s, height: 8, background: RED, marginTop: 30, borderRadius: 4}} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- composição
export const Reel: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const [top, bot] = skyAt(t);
  const flight = t >= s2 && t < SLIDE0;
  const fogIn = flight ? Math.max(0.25, ramp(t, s3 + 1.5, s3 + 4.3)) : 0;
  const white = interpolate(t, [SLIDE0 - 0.25, SLIDE0, SLIDE0 + 0.5], [0, 1, 0], clamp);
  const avA = wt(7, 'avalanche');
  const aval = t >= avA - 0.2 && t < s8 ? interpolate(t, [avA - 0.2, avA + 1.0, avA + 2.6, s8 - 0.5], [0, 1, 0.85, 0.25], clamp) : 0;
  const shake = aval > 0.3 ? Math.sin(t * 47) * 10 * aval : (t >= SLIDE0 && t < SLIDE0 + 1.2 ? Math.sin(t * 53) * 12 * (1 - (t - SLIDE0) / 1.2) : 0);
  const night = t < s2 || (t >= s4 && t < s5) || (t >= s7 && t < s8);
  const SHF = Math.round(((TIMING as any).shift || 0) * FPS);
  const fsrc = t >= FOL[0] + FOL[1] ? f - SHF : t >= FOL[0] ? Math.round(FOL[0] * FPS) : f;
  const frameNo = String(Math.min(fsrc + 1, Math.ceil((TOTAL - ((TIMING as any).shift || 0)) * FPS))).padStart(5, '0');
  return (
    <AbsoluteFill style={{background: NAVY}}>
      <style>{fontFace}</style>
      <AbsoluteFill style={{transform: `translate(${shake}px, ${shake * 0.6}px) scale(${1 + Math.abs(shake) / 400})`}}>
        <AbsoluteFill style={{background: `linear-gradient(180deg, ${top} 0%, ${bot} 62%, ${bot} 100%)`}} />
        <Img src={staticFile(`frames/${frameNo}.png`)} style={{position: 'absolute', left: 0, top: 0, width: W, height: H}} />
        {night ? <AbsoluteFill style={{background: 'rgba(8,22,44,0.28)', mixBlendMode: 'multiply'}} /> : null}
        <Fog amount={fogIn} t={t} />
        <Fog amount={aval} t={t * 3} tint="235,242,250" />
      </AbsoluteFill>
      <Snow t={t} amount={flight ? 0 : t >= s7 && t < s8 ? 1 : t >= s5 && t < s7 ? 0.35 : 0.7} speed={t >= s7 && t < s8 ? 2.5 : 1} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(4,10,20,0.55) 100%)'}} />
      <AbsoluteFill style={{background: `rgba(255,255,255,${white})`}} />
      <RouteMap t={t} />
      <Alert t={t} at={wt(6, 'canceladas') - 0.1} until={s7} text="BUSCAS CANCELADAS" />
      <Alert t={t} at={avA} until={s8} text="AVALANCHE" />
      <Counter t={t} />
      <Question t={t} />
      <Caption t={t} />
      <Continue t={t} />
      <Follow t={t} />
      {t >= FOL[0] && t < FOL[0] + FOL[1] ? null : <Tag />}
      <Audio src={staticFile('voice.wav')} />
    </AbsoluteFill>
  );
};

export const Root: React.FC = () => (
  <Composition id="AndesP1" component={Reel} durationInFrames={Math.ceil(TOTAL * FPS)} fps={FPS} width={W} height={H} />
);
