import React from 'react';
import {AbsoluteFill, Audio, Composition, Img, interpolate, spring, staticFile, useCurrentFrame, Easing} from 'remotion';
import TIMING from './timing.json';
import WORDS from './words.json';

// ---------------------------------------------------------------- guia visual (Raio-X Andes)
const FPS = 30, W = 1080, H = 1920, SAFE = 150;
const ICE = '#EEF3F7', NAVY = '#0B1D2E', STEEL = '#4A7FA6', RED = '#E0403A';
const PART = 2;
const fontFace = `
@font-face{font-family:'ID';font-weight:900;src:url(${staticFile('InterDisplay-Black.otf')})}
@font-face{font-family:'ID';font-weight:700;src:url(${staticFile('InterDisplay-Bold.otf')})}
@font-face{font-family:'ID';font-weight:600;src:url(${staticFile('InterDisplay-SemiBold.otf')})}`;

const SC: number[] = (TIMING as any).scenes.map((s: number[]) => s[0]);
const TOTAL: number = (TIMING as any).total;
const FOL: number[] = (TIMING as any).follow;
const WD = WORDS as [string, number, number][][];
const [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11] = SC;
const wt = (sc: number, w: string, k = 0) => WD[sc - 1].filter((x) => x[0].replace(/[.,:!?…“”"]/g, '').toLowerCase() === w.toLowerCase())[k][1];
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const ramp = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], clamp);

// céu por cena (atrás do 3D, que vem com fundo transparente)
type Sky = [string, string];
const SKY: [number, Sky][] = [
  [0, ['#2e3d5c', '#d2b3a2']], [s2, ['#4f7aa6', '#c9d9e8']], [s3, ['#3f6d9e', '#d6e4ef']],
  [s5, ['#6b93bd', '#e4dccb']], [s8, ['#5b84ad', '#d6e2ec']], [s9, ['#262a45', '#c78d72']], [s10, ['#1a1d33', '#8c6a5e']],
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
  if (t < s2 + 0.3 || t >= s9) return null;
  if (t < s3) return [61, false];
  if (t < s4) return [Math.round(interpolate(t, [s3, s4], [61, 63], clamp)), false];
  if (t < s5) return [Math.round(interpolate(t, [s4, s5 - 0.3], [63, 68], clamp)), false];
  if (t < s7) return [69, false];
  if (t < s8) return [69, false];
  return [t >= wt(8, '16') - 0.1 ? 72 : 71, t >= wt(8, '16') - 0.1];
};
const Counter: React.FC<{t: number}> = ({t}) => {
  const d = dayAt(t); if (!d) return null;
  const [n, red] = d;
  const a = ramp(t, s2 + 0.3, s2 + 0.7);
  return (
    <div style={{position: 'absolute', left: 60, top: SAFE + 110, opacity: a, fontFamily: 'ID', fontWeight: 900, fontSize: 72, color: ICE, letterSpacing: 2, textShadow: '0 3px 14px rgba(0,0,0,0.5)'}}>
      DIA <span style={{color: red ? '#7fd1a0' : STEEL}}>{n}</span>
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
  const z = interpolate(t, [0, FOL[0]], [1.05, 1], clamp);
  const hi = (w: string) => { const a = wt(1, w); return t >= a ? ICE : 'rgba(238,243,247,0.55)'; };
  return (
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(5,13,24,0.1) 0%, rgba(5,13,24,0.1) 40%, rgba(5,13,24,0.88) 100%)'}}>
      <div style={{position: 'absolute', left: 70, right: 70, top: 1060, transform: `scale(${z})`, transformOrigin: 'left top'}}>
        <div style={{fontFamily: 'ID', fontWeight: 700, fontSize: 40, letterSpacing: 8, color: STEEL, marginBottom: 18}}>PARTE 2 · O RESGATE</div>
        <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 84, lineHeight: 1.04, color: ICE, letterSpacing: -1}}>
          Abandonados pelas buscas e atingidos por uma <span style={{color: RED}}>avalanche</span>, <span style={{color: hi('dois')}}>dois sobreviventes partiram a pé pelos Andes.</span>
        </div>
        <div style={{fontFamily: 'ID', fontWeight: 600, fontSize: 52, color: hi('Sem'), marginTop: 26}}>Sem saber o que havia do outro lado.</div>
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

// mapa da travessia (esquemático)
const RouteMap: React.FC<{t: number}> = ({t}) => {
  const a0 = s3 - 0.1, a1 = wt(3, 'Lá') + 0.2;
  if (t < a0 || t >= a1 + 0.4) return null;
  const op = Math.min(ramp(t, a0, a0 + 0.3), 1 - ramp(t, a1, a1 + 0.4));
  const draw = ramp(t, s3 + 0.3, a1 - 0.3);
  const A = [880, 700], M = [560, 560], B = [190, 760];
  const L1 = Math.hypot(M[0] - A[0], M[1] - A[1]), L2 = Math.hypot(B[0] - M[0], B[1] - M[1]), LT = L1 + L2;
  const d = draw * LT;
  const pt = d <= L1 ? [A[0] + (M[0] - A[0]) * d / L1, A[1] + (M[1] - A[1]) * d / L1] : [M[0] + (B[0] - M[0]) * (d - L1) / L2, M[1] + (B[1] - M[1]) * (d - L1) / L2];
  const path = d <= L1 ? `M${A[0]},${A[1]} L${pt[0]},${pt[1]}` : `M${A[0]},${A[1]} L${M[0]},${M[1]} L${pt[0]},${pt[1]}`;
  const peaks = [];
  for (let k = 0; k < 26; k++) { const px = 120 + ((k * 137) % 840), py = 460 + ((k * 89) % 380); const s = 22 + (k % 4) * 8;
    peaks.push(<polygon key={k} points={`${px - s},${py + s * 0.7} ${px},${py - s} ${px + s},${py + s * 0.7}`} fill="#8aa3ba" stroke="#dbe6ef" strokeWidth={2} opacity={0.55} />); }
  return (
    <AbsoluteFill style={{opacity: op}}>
      <div style={{position: 'absolute', left: 30, top: 380, width: 1020, height: 560, borderRadius: 30, background: 'rgba(11,29,46,0.88)', border: `2px solid ${STEEL}`}} />
      <svg width={W} height={H} style={{position: 'absolute'}}>
        {peaks}
        <line x1={700} y1={420} x2={640} y2={920} stroke={ICE} strokeWidth={3} strokeDasharray="6 10" opacity={0.6} />
        <text x={712} y={905} fill={ICE} opacity={0.7} fontFamily="ID" fontWeight={700} fontSize={26}>FRONTEIRA</text>
        <text x={150} y={890} fill={ICE} opacity={0.7} fontFamily="ID" fontWeight={700} fontSize={30}>CHILE</text>
        <text x={830} y={890} fill={ICE} opacity={0.7} fontFamily="ID" fontWeight={700} fontSize={30}>ARGENTINA</text>
        <path d={path} fill="none" stroke="white" strokeWidth={7} strokeDasharray="20 14" />
        <circle cx={A[0]} cy={A[1]} r={16} fill={RED} /><text x={A[0] - 10} y={A[1] + 58} fill={ICE} fontFamily="ID" fontWeight={700} fontSize={32} textAnchor="middle">avião</text>
        {draw > 0.5 ? <g><polygon points={`${M[0] - 26},${M[1] + 18} ${M[0]},${M[1] - 26} ${M[0] + 26},${M[1] + 18}`} fill={ICE} /><text x={M[0]} y={M[1] - 44} fill={ICE} fontFamily="ID" fontWeight={900} fontSize={34} textAnchor="middle">cume +4.600 m</text></g> : null}
        {draw > 0.97 ? <g><circle cx={B[0]} cy={B[1]} r={14} fill="#7fd1a0" /><text x={B[0] + 4} y={B[1] + 54} fill={ICE} fontFamily="ID" fontWeight={700} fontSize={30} textAnchor="middle">vale no Chile</text></g> : null}
        <circle cx={pt[0]} cy={pt[1]} r={11} fill="white" />
        <text x={90} y={450} fill={STEEL} fontFamily="ID" fontWeight={700} fontSize={32} letterSpacing={4}>A TRAVESSIA · 12 A 20 DE DEZEMBRO</text>
      </svg>
    </AbsoluteFill>
  );
};

const Note: React.FC<{t: number}> = ({t}) => {
  const a = wt(6, 'Venho') - 0.15; if (t < a || t >= s7) return null;
  const s = spring({frame: Math.round((t - a) * FPS), fps: FPS, config: {damping: 12, stiffness: 150}});
  const out = 1 - ramp(t, s7 - 0.35, s7);
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', opacity: out}}>
      <div style={{width: 820, padding: '48px 56px', background: '#f3efe3', borderRadius: 10, transform: `rotate(${-3 + 3 * (1 - s)}deg) scale(${0.7 + 0.3 * s})`, boxShadow: '0 20px 60px rgba(0,0,0,0.45)', marginTop: -180}}>
        <div style={{fontFamily: 'ID', fontWeight: 700, fontSize: 28, letterSpacing: 4, color: '#8a7a62', marginBottom: 20}}>BILHETE DE NANDO PARRADO (TRADUÇÃO)</div>
        <div style={{fontFamily: 'Georgia, serif', fontStyle: 'italic', fontSize: 62, lineHeight: 1.25, color: '#2a2a2a'}}>“Venho de um avião que caiu nas montanhas. Estamos caminhando há 10 dias.”</div>
      </div>
    </AbsoluteFill>
  );
};

const Reveal: React.FC<{t: number}> = ({t}) => {
  const a = wt(8, '16') - 0.1; if (t < a || t >= s9) return null;
  const s = spring({frame: Math.round((t - a) * FPS), fps: FPS, config: {damping: 11, stiffness: 170}});
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 560, textAlign: 'center', transform: `scale(${0.6 + 0.4 * s})`, opacity: Math.min(1, s * 1.4)}}>
      <div style={{display: 'inline-block', padding: '26px 48px', borderRadius: 26, background: 'rgba(11,29,46,0.85)', border: `3px solid ${ICE}`}}>
        <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 170, lineHeight: 1, color: ICE}}>16</div>
        <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 62, color: ICE, letterSpacing: 2}}>SOBREVIVENTES</div>
        <div style={{fontFamily: 'ID', fontWeight: 700, fontSize: 40, color: STEEL, marginTop: 8, letterSpacing: 3}}>DEPOIS DE 72 DIAS</div>
      </div>
    </div>
  );
};

const Film: React.FC<{t: number}> = ({t}) => {
  if (t < s10 - 0.1 || t >= s11) return null;
  const s = spring({frame: Math.round((t - s10 + 0.1) * FPS), fps: FPS, config: {damping: 13, stiffness: 150}});
  return (
    <AbsoluteFill style={{background: `rgba(11,29,46,${0.78 * Math.min(1, s)})`, justifyContent: 'center', alignItems: 'center'}}>
      <div style={{fontFamily: 'ID', fontWeight: 700, fontSize: 46, color: STEEL, letterSpacing: 10, opacity: s}}>PARA ASSISTIR</div>
      <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 118, color: ICE, lineHeight: 1.02, textAlign: 'center', marginTop: 22, transform: `scale(${0.8 + 0.2 * s})`}}>A Sociedade<br />da Neve</div>
      <div style={{marginTop: 34, padding: '14px 34px', borderRadius: 14, background: '#E50914', color: 'white', fontFamily: 'ID', fontWeight: 900, fontSize: 46, opacity: s}}>Netflix · 2023</div>
    </AbsoluteFill>
  );
};

const Ask: React.FC<{t: number}> = ({t}) => {
  if (t < s11) return null;
  const s = spring({frame: Math.round((t - s11) * FPS), fps: FPS, config: {damping: 12, stiffness: 160}});
  const s2_ = spring({frame: Math.round((t - wt(11, 'Responda') + 0.1) * FPS), fps: FPS, config: {damping: 12, stiffness: 160}});
  return (
    <AbsoluteFill style={{background: 'rgba(11,29,46,0.85)', justifyContent: 'center', alignItems: 'center', padding: 70}}>
      <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 104, lineHeight: 1.05, color: ICE, textAlign: 'center', transform: `scale(${0.8 + 0.2 * s})`, opacity: s}}>
        E vocês, sabem qual foi <span style={{color: STEEL}}>essa decisão?</span>
      </div>
      <div style={{marginTop: 50, padding: '20px 44px', borderRadius: 20, background: STEEL, color: 'white', fontFamily: 'ID', fontWeight: 900, fontSize: 58, opacity: s2_, transform: `scale(${0.8 + 0.2 * s2_})`}}>Responda nos comentários 👇</div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- composição
export const Reel: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const [top, bot] = skyAt(t);
  const valley = t >= s5 && t < s8;
  const snow = valley ? 0 : t < s5 ? 0.45 : t >= s9 ? 0.5 : 0.2;
  const SHF = Math.round(((TIMING as any).shift || 0) * FPS);
  const fsrc = t >= FOL[0] + FOL[1] ? f - SHF : t >= FOL[0] ? Math.round(FOL[0] * FPS) : f;
  const frameNo = String(Math.min(fsrc + 1, 2858)).padStart(5, '0');
  const capOn = t < s10 - 0.1;
  return (
    <AbsoluteFill style={{background: NAVY}}>
      <style>{fontFace}</style>
      <AbsoluteFill style={{background: `linear-gradient(180deg, ${top} 0%, ${bot} 62%, ${bot} 100%)`}} />
      <Img src={staticFile(`frames/${frameNo}.png`)} style={{position: 'absolute', left: 0, top: 0, width: W, height: H}} />
      {t >= s9 ? <AbsoluteFill style={{background: 'rgba(40,20,30,0.25)', mixBlendMode: 'multiply'}} /> : null}
      <Fog amount={t >= s3 && t < s4 ? 0.18 : 0} t={t} />
      <Snow t={t} amount={snow} speed={t < s5 ? 1.8 : 1} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(4,10,20,0.55) 100%)'}} />
      <RouteMap t={t} />
      <Note t={t} />
      <Reveal t={t} />
      <Counter t={t} />
      <Question t={t} />
      {capOn ? <Caption t={t} /> : null}
      <Film t={t} />
      <Ask t={t} />
      <Follow t={t} />
      {t >= FOL[0] && t < FOL[0] + FOL[1] ? null : <Tag />}
      <Audio src={staticFile('voice.wav')} />
    </AbsoluteFill>
  );
};

export const Root: React.FC = () => (
  <Composition id="AndesP2" component={Reel} durationInFrames={Math.ceil(TOTAL * FPS)} fps={FPS} width={W} height={H} />
);
