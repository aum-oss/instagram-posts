import React from 'react';
import {AbsoluteFill, Audio, Composition, Img, interpolate, spring, staticFile, useCurrentFrame, Easing} from 'remotion';
import TIMING from './timing.json';
import WORDS from './words.json';

// ---------------------------------------------------------------- guia visual (Raio-X Os 33)
const FPS = 30, W = 1080, H = 1920, SAFE = 150;
const ICE = '#EEF3F7', NAVY = '#0B1D2E', STEEL = '#4A7FA6', RED = '#E0403A';
const fontFace = `
@font-face{font-family:'ID';font-weight:900;src:url(${staticFile('InterDisplay-Black.otf')})}
@font-face{font-family:'ID';font-weight:700;src:url(${staticFile('InterDisplay-Bold.otf')})}
@font-face{font-family:'ID';font-weight:600;src:url(${staticFile('InterDisplay-SemiBold.otf')})}`;

const SC: number[] = (TIMING as any).scenes.map((s: number[]) => s[0]);
const TOTAL: number = (TIMING as any).total;
const FOL: number[] = (TIMING as any).follow;
const WD = WORDS as [string, number, number][][];
const [s1, s2, s3, s4, s5, s6, s7, s8] = SC;
const wt = (sc: number, w: string, k = 0) => WD[sc - 1].filter((x) => x[0].replace(/[.,:!?…“”"]/g, '').toLowerCase() === w.toLowerCase())[k][1];
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const ramp = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], clamp);

// céu por cena (atrás do 3D, que vem com fundo transparente)
type Sky = [string, string];
const SKY: [number, Sky][] = [
  [0, ['#c98b5a', '#f0cfa0']], [s2, ['#7aa7d0', '#e8d6b8']], [s2 + 4.6, ['#120d0a', '#2a1e17']],
  [s7, ['#7aa7d0', '#ead9bd']], [wt(7, 'Eles'), ['#120d0a', '#2a1e17']], [s8 - 2.6, ['#7aa7d0', '#ead9bd']], [s8, ['#3a2f4a', '#d99066']],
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
  if (t < s4 || t >= s7) return null;
  if (t < s5) return [1, false];
  if (t < s6) return [Math.round(interpolate(t, [s5 + 0.5, s6 - 0.3], [2, 16], clamp)), false];
  return [17, true];
};
const Counter: React.FC<{t: number}> = ({t}) => {
  const d = dayAt(t); if (!d) return null;
  const [n, red] = d;
  const a = ramp(t, s4, s4 + 0.3);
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
      RAIO-X · <span style={{color: STEEL}}>OS 33 · CHILE 2010</span>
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
const GOLD = '#E8B53A';
const Question: React.FC<{t: number}> = ({t}) => {
  if (t >= FOL[0]) return null;
  const z = interpolate(t, [0, FOL[0]], [1.06, 1], clamp);
  return (
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(10,6,4,0.05) 0%, rgba(10,6,4,0.1) 45%, rgba(10,6,4,0.88) 100%)'}}>
      <div style={{position: 'absolute', left: 70, right: 70, top: 1120, transform: `scale(${z})`, transformOrigin: 'left top'}}>
        <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 104, lineHeight: 1.02, color: ICE, letterSpacing: -1}}>
          Como um <span style={{color: GOLD}}>bilhete de papel</span> salvou <span style={{color: RED}}>33 homens</span> enterrados vivos?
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

// mapa da travessia (esquemático)

const Chip: React.FC<{t: number; at: number; until: number; top: number; bg?: string; fg?: string; size?: number; children: React.ReactNode}> = ({t, at, until, top, bg = ICE, fg = NAVY, size = 64, children}) => {
  if (t < at || t >= until) return null;
  const s = spring({frame: Math.round((t - at) * FPS), fps: FPS, config: {damping: 11, stiffness: 190}});
  const o = 1 - ramp(t, until - 0.25, until);
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top, textAlign: 'center', opacity: Math.min(o, s * 1.3), transform: `scale(${0.7 + 0.3 * s})`}}>
      <span style={{display: 'inline-block', padding: '16px 34px', borderRadius: 20, background: bg, color: fg, fontFamily: 'ID', fontWeight: 900, fontSize: size, lineHeight: 1.1, boxShadow: '0 10px 40px rgba(0,0,0,0.4)'}}>{children}</span>
    </div>
  );
};

// régua de profundidade no plano geral do corte
const Ruler: React.FC<{t: number}> = ({t}) => {
  const a = s2 - 0.05, b = s2 + 4.6; if (t < a || t >= b) return null;
  const d = ramp(t, s2 + 0.3, s2 + 2.4); const op = 1 - ramp(t, b - 0.3, b);
  const y0 = 262, y1 = 1585; const y = y0 + (y1 - y0) * d;
  return (
    <AbsoluteFill style={{opacity: op}}>
      <svg width={W} height={H} style={{position: 'absolute'}}>
        <line x1={960} y1={y0} x2={960} y2={y} stroke={GOLD} strokeWidth={8} />
        <line x1={930} y1={y0} x2={990} y2={y0} stroke={GOLD} strokeWidth={8} />
        {d > 0.98 ? <line x1={930} y1={y1} x2={990} y2={y1} stroke={GOLD} strokeWidth={8} /> : null}
        {d > 0.98 ? <circle cx={600} cy={1590} r={70 + 8 * Math.sin(t * 6)} fill="none" stroke={RED} strokeWidth={8} /> : null}
      </svg>
      <div style={{position: 'absolute', right: 140, top: (y0 + y) / 2 - 60, fontFamily: 'ID', fontWeight: 900, fontSize: 110, color: GOLD, textShadow: '0 4px 20px rgba(0,0,0,0.6)'}}>{Math.round(700 * d)} m</div>
    </AbsoluteFill>
  );
};

const Card33: React.FC<{t: number}> = ({t}) => {
  const a = WD[6][WD[6].length - 1][1] - 0.3; if (t < a || t >= s8) return null;
  const s = spring({frame: Math.round((t - a) * FPS), fps: FPS, config: {damping: 11, stiffness: 170}});
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 520, textAlign: 'center', transform: `scale(${0.6 + 0.4 * s})`, opacity: Math.min(1, s * 1.4)}}>
      <div style={{display: 'inline-block', padding: '26px 52px', borderRadius: 26, background: 'rgba(11,29,46,0.85)', border: `3px solid ${GOLD}`}}>
        <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 180, lineHeight: 1, color: ICE}}>33</div>
        <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 70, color: ICE, letterSpacing: 2}}>VIVOS</div>
        <div style={{fontFamily: 'ID', fontWeight: 700, fontSize: 42, color: GOLD, marginTop: 8, letterSpacing: 3}}>DEPOIS DE 69 DIAS</div>
      </div>
    </div>
  );
};

const Final: React.FC<{t: number}> = ({t}) => {
  if (t < s8 - 0.1) return null;
  const s = spring({frame: Math.round((t - s8 + 0.1) * FPS), fps: FPS, config: {damping: 13, stiffness: 150}});
  const q = wt(8, 'Você'); const s2_ = spring({frame: Math.round((t - q + 0.1) * FPS), fps: FPS, config: {damping: 12, stiffness: 160}});
  const r = wt(8, 'Responde'); const s3_ = spring({frame: Math.round((t - r + 0.1) * FPS), fps: FPS, config: {damping: 12, stiffness: 160}});
  return (
    <AbsoluteFill style={{background: `rgba(11,29,46,${0.72 * Math.min(1, s)})`, justifyContent: 'center', alignItems: 'center', padding: 70}}>
      <div style={{fontFamily: 'ID', fontWeight: 700, fontSize: 42, color: GOLD, letterSpacing: 10, opacity: s}}>PARA ASSISTIR</div>
      <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 120, color: ICE, marginTop: 10, transform: `scale(${0.8 + 0.2 * s})`}}>Os 33 <span style={{fontSize: 60, color: GOLD}}>(2015)</span></div>
      {t >= q - 0.1 ? <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 78, lineHeight: 1.08, color: ICE, textAlign: 'center', marginTop: 70, opacity: s2_, transform: `scale(${0.85 + 0.15 * s2_})`}}>Você aguentaria <span style={{color: RED}}>17 dias</span> sem saber se alguém vinha?</div> : null}
      {t >= r - 0.1 ? <div style={{marginTop: 46, padding: '20px 54px', borderRadius: 20, background: STEEL, color: 'white', fontFamily: 'ID', fontWeight: 900, fontSize: 62, opacity: s3_, transform: `scale(${0.8 + 0.2 * s3_})`}}>Sim ou não? 👇</div> : null}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- composição
const LA = wt(5, 'Lá'); const S7B = wt(7, 'Eles');
export const Reel: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const [top, bot] = skyAt(t);
  const under = (t >= s2 + 4.6 && t < s7) || (t >= S7B && t < s8 - 2.6);
  const frameNo = String(Math.min(f + 1, Math.ceil(TOTAL * FPS))).padStart(5, '0');
  const dust = t >= s3 + 1.4 && t < s4 ? interpolate(t, [s3 + 1.4, s3 + 3.0, s4], [0, 0.85, 0.5], clamp) : 0;
  const shake = t >= s3 + 1.5 && t < s3 + 4.2 ? Math.sin(t * 51) * 12 * (1 - (t - s3 - 1.5) / 2.7) : (t >= s6 + 2.2 && t < s6 + 2.8 ? Math.sin(t * 60) * 8 : 0);
  const capOn = t >= FOL[0] + FOL[1] && t < s8 - 0.1;
  return (
    <AbsoluteFill style={{background: NAVY}}>
      <style>{fontFace}</style>
      <AbsoluteFill style={{transform: `translate(${shake}px, ${shake * 0.5}px) scale(${1 + Math.abs(shake) / 500})`}}>
        <AbsoluteFill style={{background: `linear-gradient(180deg, ${top} 0%, ${bot} 70%, ${bot} 100%)`}} />
        <Img src={staticFile(`frames/${frameNo}.png`)} style={{position: 'absolute', left: 0, top: 0, width: W, height: H}} />
        {under ? <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(8,5,3,0.6) 100%)'}} /> : null}
        <Fog amount={dust} t={t} tint="120,96,78" />
      </AbsoluteFill>
      <Snow t={t} amount={under ? 0.35 : 0} speed={0.25} size={0.6} />
      <Ruler t={t} />
      <Chip t={t} at={wt(2, '200') - 0.05} until={s2 + 4.6} top={1240} bg={ICE} fg={NAVY} size={58}>≈ 200 andares de rocha</Chip>
      <Chip t={t} at={wt(2, '17') - 0.05} until={s3} top={640} bg={RED} fg="white" size={62}>17 dias sem notícias</Chip>
      <Alert t={t} at={wt(4, 'comida') - 0.1} until={s5} text="COMIDA PARA 2 DIAS" />
      <Chip t={t} at={wt(5, 'duas') - 0.05} until={LA} top={560} bg={ICE} fg={NAVY} size={52}>2 colheres de atum + ½ copo de leite<br />a cada 48 horas</Chip>
      <Chip t={t} at={LA + 2.7} until={s6} top={560} bg={RED} fg="white" size={56}>sondas erram o refúgio ✕</Chip>
      <Chip t={t} at={s6 + 2.4} until={s7} top={560} bg="#2f9e62" fg="white" size={58}>a broca atravessou o teto!</Chip>
      <Chip t={t} at={wt(7, 'Estamos') - 0.1} until={S7B} top={1180} bg="#f3efe3" fg="#2a2a2a" size={54}>“Estamos bem no refúgio, os 33.”</Chip>
      <Chip t={t} at={wt(7, 'Fênix') - 0.1} until={wt(7, 'vivos', 0) - 0.4} top={560} bg={ICE} fg={NAVY} size={58}>cápsula Fênix · 622 m de túnel</Chip>
      <Card33 t={t} />
      <Counter t={t} />
      <Question t={t} />
      {capOn ? <Caption t={t} /> : null}
      <Final t={t} />
      <Follow t={t} />
      {t >= FOL[0] && t < FOL[0] + FOL[1] ? null : <Tag />}
      <Audio src={staticFile('voice.wav')} />
    </AbsoluteFill>
  );
};

export const Root: React.FC = () => (
  <Composition id="Mineiros" component={Reel} durationInFrames={Math.ceil(TOTAL * FPS)} fps={FPS} width={W} height={H} />
);
