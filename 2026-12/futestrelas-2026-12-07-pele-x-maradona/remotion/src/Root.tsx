import React from 'react';
import {
  AbsoluteFill, Composition, Img, Sequence, interpolate, spring, staticFile,
  useCurrentFrame, useVideoConfig, Easing,
} from 'remotion';

const FPS = 30;
const T = Math.round(0.3 * FPS); // transição 0,3 s
const BG = '#0a0d0b';
const GOLD = '#d6aa3c';
const GREEN = '#2fd16b';
const WHITE = '#f6f3ea';
const DIM = 'rgba(246,243,234,0.55)';
const SAFE = 150;

const fontFace = `
@font-face{font-family:'ID';font-weight:900;src:url(${staticFile('InterDisplay-Black.otf')})}
@font-face{font-family:'ID';font-weight:700;src:url(${staticFile('InterDisplay-Bold.otf')})}
@font-face{font-family:'ID';font-weight:600;src:url(${staticFile('InterDisplay-SemiBold.otf')})}
@font-face{font-family:'CI';src:url(${staticFile('Cardo-Italic.ttf')})}`;

type Side = {photo: string; pos: string; big: string; sub: string};
type Card = {
  title: string; pele: Side; mara: Side; winner: 'P' | 'M'; note?: string;
};

const CARDS: Card[] = [
  {title: 'COPAS DO MUNDO', winner: 'P',
    pele: {photo: 'pele70', pos: '44% 20%', big: '3', sub: '1958 · 1962 · 1970'},
    mara: {photo: 'mara_copa', pos: '50% 15%', big: '1', sub: '1986'}},
  {title: 'PELA SELEÇÃO', winner: 'P',
    pele: {photo: 'pele_cz', pos: '80% 40%', big: '77', sub: 'gols em 92 jogos'},
    mara: {photo: 'mara_bel', pos: '40% 40%', big: '34', sub: 'gols em 91 jogos'}},
  {title: 'GOLS NA CARREIRA', winner: 'P', note: 'Só jogos oficiais. Com amistosos, Pelé passa de 1.200.',
    pele: {photo: 'pele_jump', pos: '70% 22%', big: '757', sub: 'gols oficiais'},
    mara: {photo: 'mara_arg', pos: '52% 35%', big: '346', sub: 'gols oficiais'}},
  {title: 'TÍTULOS POR CLUBE', winner: 'P',
    pele: {photo: 'pele_santos', pos: '30% 30%', big: '10', sub: '2 Libertadores\n2 Mundiais\n6 Brasileiros'},
    mara: {photo: 'mara_nap', pos: '35% 30%', big: '3', sub: '2 Italianos\n1 Copa da UEFA'}},
  {title: 'MOMENTO MAIS FAMOSO', winner: 'M', note: 'Gol do Século: eleito em votação no site da FIFA (2002).',
    pele: {photo: 'pele58', pos: '27% 50%', big: '1958', sub: 'Gol na final, aos 17 anos'},
    mara: {photo: 'mara_mano', pos: '50% 20%', big: '1986', sub: 'Mão de Deus e Gol do Século'}},
];

const FINAL = {
  title: 'PLACAR FINAL',
  line: 'Mas a FIFA dividiu o prêmio de Jogador do Século entre os dois.',
  ask: 'E pra você, quem foi o maior? Comenta 👇',
};

// Regra de leitura: 1,5 s + 0,35 s por palavra, mín 3 s, máx 7 s
const words = (s: string) => s.replace(/[·|+]/g, ' ').split(/\s+/).filter((w) => w && !/^\p{Extended_Pictographic}$/u.test(w)).length;
const readSec = (txt: string) => Math.min(7, Math.max(3, 1.5 + 0.35 * words(txt)));
const cardText = (c: Card) =>
  [c.title, 'PELÉ', c.pele.big, c.pele.sub, 'MARADONA', c.mara.big, c.mara.sub, c.note ?? ''].join(' ');
const finalText = [FINAL.title, 'PELÉ 4 x 1 MARADONA', FINAL.line, FINAL.ask].join(' ');

const SEGS: {kind: string; dur: number; i?: number}[] = [
  {kind: 'open', dur: Math.round(1.5 * FPS)},
  ...CARDS.map((c, i) => ({kind: 'card', i, dur: Math.round(readSec(cardText(c)) * FPS)})),
  {kind: 'final', dur: Math.round(readSec(finalText) * FPS)},
  {kind: 'follow', dur: Math.round(2.5 * FPS)},
];
// from = início de leitura do segmento menos a transição; len = transição + leitura
let t0 = 0;
const TL = SEGS.map((s, k) => {
  const r = {...s, from: k === 0 ? 0 : t0 - T, len: s.dur + (k === 0 ? 0 : T)};
  t0 = r.from + r.len;
  return r;
});
export const TOTAL = TL[TL.length - 1].from + TL[TL.length - 1].len;

const score = (upto: number) => {
  let p = 0, m = 0;
  CARDS.slice(0, upto + 1).forEach((c) => (c.winner === 'P' ? p++ : m++));
  return [p, m];
};

const Fade: React.FC<{len: number; first: boolean; last: boolean; children: React.ReactNode}> = ({len, first, last, children}) => {
  const f = useCurrentFrame();
  const o = Math.min(
    first ? 1 : interpolate(f, [0, T], [0, 1], {extrapolateRight: 'clamp'}),
    last ? 1 : interpolate(f, [len - T, len], [1, 1], {extrapolateLeft: 'clamp'}),
  );
  return <AbsoluteFill style={{opacity: o}}>{children}</AbsoluteFill>;
};

const Grain: React.FC = () => (
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 35%, rgba(255,255,255,0.06), rgba(0,0,0,0) 60%), linear-gradient(180deg, #0f1511 0%, #070908 100%)'}} />
);

const Logo: React.FC = () => (
  <Img src={staticFile('logo.png')} style={{position: 'absolute', left: 48, top: SAFE + 6, height: 58}} />
);

const Photo: React.FC<{src: string; pos: string; style?: React.CSSProperties; zoom?: number}> = ({src, pos, style, zoom = 1}) => (
  <div style={{overflow: 'hidden', ...style}}>
    <Img src={staticFile(src + '.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, transform: `scale(${zoom})`, filter: 'contrast(1.08) saturate(1.05)'}} />
  </div>
);

const Scoreboard: React.FC<{p: number; m: number; pop: number}> = ({p, m, pop}) => (
  <div style={{position: 'absolute', right: 40, top: SAFE, display: 'flex', alignItems: 'center', gap: 14,
    background: 'rgba(8,10,9,0.86)', border: `2px solid ${GOLD}`, borderRadius: 16, padding: '10px 20px',
    fontFamily: 'ID', fontWeight: 700, fontSize: 34, color: WHITE, transform: `scale(${1 + 0.12 * pop})`, transformOrigin: 'right top'}}>
    <span>PELÉ</span>
    <span style={{fontWeight: 900, fontSize: 44, color: GOLD}}>{p} x {m}</span>
    <span>MARADONA</span>
  </div>
);

const Open: React.FC = () => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, 45], [1.14, 1.0], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const vs = spring({frame: f, fps: FPS, config: {damping: 11, stiffness: 180}});
  return (
    <AbsoluteFill style={{background: BG}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 1190, clipPath: 'polygon(0 0, 100% 0, 100% 61.3%, 0 100%)'}}>
        <Photo src="pele70" pos="44% 15%" zoom={z} style={{width: '100%', height: '100%'}} />
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 730, height: 1190, clipPath: 'polygon(100% 0, 100% 100%, 0 100%, 0 38.7%)'}}>
        <Photo src="mara_copa" pos="50% 22%" zoom={z} style={{width: '100%', height: '100%'}} />
      </div>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.35) 0%, rgba(0,0,0,0) 25%, rgba(0,0,0,0) 75%, rgba(0,0,0,0.45) 100%)'}} />
      <svg width={1080} height={1920} style={{position: 'absolute'}}>
        <line x1={0} y1={1920 * 0.62} x2={1080} y2={1920 * 0.38} stroke={GOLD} strokeWidth={10} />
      </svg>
      <div style={{position: 'absolute', left: 0, right: 0, top: 960 - 190, textAlign: 'center', transform: `scale(${0.7 + 0.3 * vs})`}}>
        <div style={{display: 'inline-block', background: 'rgba(8,10,9,0.9)', padding: '26px 44px 30px', borderRadius: 24, border: `3px solid ${GOLD}`}}>
          <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 118, lineHeight: 1, color: WHITE, letterSpacing: -2}}>
            PELÉ <span style={{color: GOLD}}>x</span> MARADONA
          </div>
          <div style={{fontFamily: 'CI', fontSize: 74, color: GOLD, marginTop: 14}}>Quem foi o maior?</div>
        </div>
      </div>
      <Logo />
    </AbsoluteFill>
  );
};

const Column: React.FC<{name: string; side: Side; win: boolean; f: number; delay: number}> = ({name, side, win, f, delay}) => {
  const s = spring({frame: f - delay, fps: FPS, config: {damping: 14, stiffness: 160}});
  const g = interpolate(f, [delay + 18, delay + 30], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const color = win ? GREEN : WHITE;
  const bigSize = side.big.length > 3 ? 168 : 230;
  return (
    <div style={{flex: 1, textAlign: 'center', padding: '36px 16px 44px', borderRadius: 26, minHeight: 470, boxSizing: 'border-box',
      border: `4px solid ${win ? `rgba(47,209,107,${g})` : 'rgba(246,243,234,0.12)'}`,
      background: win ? `rgba(47,209,107,${0.10 * g})` : 'rgba(255,255,255,0.03)',
      opacity: interpolate(s, [0, 1], [0, 1]), transform: `translateY(${(1 - s) * 40}px)`}}>
      <div style={{fontFamily: 'ID', fontWeight: 700, fontSize: 44, letterSpacing: 3, color: win ? GREEN : DIM}}>
        {name}{win ? ' ✓' : ''}
      </div>
      <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: bigSize, lineHeight: 1.05, color, letterSpacing: -3, margin: '6px 0 8px'}}>{side.big}</div>
      <div style={{fontFamily: 'ID', fontWeight: 600, fontSize: 48, lineHeight: 1.2, color: WHITE, whiteSpace: 'pre-line'}}>{side.sub}</div>
    </div>
  );
};

const CardView: React.FC<{i: number}> = ({i}) => {
  const c = CARDS[i];
  const f = useCurrentFrame() - T; // tempo de leitura conta depois da transição
  const [p, m] = score(i);
  const pop = interpolate(f, [30, 36, 46], [0, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const zoom = interpolate(f, [-T, 200], [1.0, 1.06], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: BG}}>
      <Grain />
      <div style={{position: 'absolute', top: 0, left: 0, right: 0, height: 900, display: 'flex', gap: 8}}>
        <Photo src={c.pele.photo} pos={c.pele.pos} zoom={zoom} style={{flex: 1, height: '100%'}} />
        <Photo src={c.mara.photo} pos={c.mara.pos} zoom={zoom} style={{flex: 1, height: '100%'}} />
      </div>
      <AbsoluteFill style={{background: `linear-gradient(180deg, rgba(10,13,11,0.55) 0%, rgba(10,13,11,0) 20%, rgba(10,13,11,0) 36%, ${BG} 47%)`}} />
      <div style={{position: 'absolute', left: 50, right: 50, top: 760, textAlign: 'center'}}>
        <div style={{fontFamily: 'ID', fontWeight: 600, fontSize: 32, letterSpacing: 6, color: GOLD}}>{`${i + 1} / ${CARDS.length}`}</div>
        <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 84, color: WHITE, letterSpacing: -1, lineHeight: 1.05, marginTop: 8}}>{c.title}</div>
      </div>
      <div style={{position: 'absolute', left: 44, right: 44, top: 1010, display: 'flex', gap: 24}}>
        <Column name="PELÉ" side={c.pele} win={c.winner === 'P'} f={f} delay={0} />
        <Column name="MARADONA" side={c.mara} win={c.winner === 'M'} f={f} delay={5} />
      </div>
      {c.note ? (
        <div style={{position: 'absolute', left: 60, right: 60, bottom: SAFE + 30, textAlign: 'center', fontFamily: 'CI', fontSize: 56, lineHeight: 1.25, color: GOLD}}>{c.note}</div>
      ) : null}
      <Scoreboard p={p} m={m} pop={pop} />
      <Logo />
    </AbsoluteFill>
  );
};

const FinalView: React.FC = () => {
  const f = useCurrentFrame() - T;
  const s = spring({frame: f, fps: FPS, config: {damping: 12, stiffness: 150}});
  const s2 = interpolate(f, [24, 36], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: BG}}>
      <div style={{position: 'absolute', top: 0, left: 0, right: 0, height: 760, display: 'flex', gap: 8, opacity: 0.75}}>
        <Photo src="pele_cz" pos="80% 40%" style={{flex: 1, height: '100%'}} />
        <Photo src="mara_copa" pos="50% 15%" style={{flex: 1, height: '100%'}} />
      </div>
      <AbsoluteFill style={{background: `linear-gradient(180deg, rgba(10,13,11,0.5) 0%, rgba(10,13,11,0) 20%, ${BG} 40%)`}} />
      <div style={{position: 'absolute', left: 50, right: 50, top: 640, textAlign: 'center', fontFamily: 'ID', color: WHITE}}>
        <div style={{fontWeight: 600, fontSize: 40, letterSpacing: 8, color: GOLD}}>{FINAL.title}</div>
        <div style={{fontWeight: 900, fontSize: 104, lineHeight: 1.1, marginTop: 10, transform: `scale(${0.8 + 0.2 * s})`, opacity: s}}>
          <span style={{color: GREEN}}>PELÉ 4</span> <span style={{color: GOLD}}>x</span> 1 MARADONA
        </div>
        <div style={{fontFamily: 'CI', fontSize: 58, lineHeight: 1.25, marginTop: 50, color: WHITE, opacity: s2}}>{FINAL.line}</div>
        <div style={{marginTop: 70, display: 'inline-block', background: GOLD, color: BG, borderRadius: 22, padding: '26px 40px', fontWeight: 900, fontSize: 60, lineHeight: 1.15, opacity: s2}}>
          {FINAL.ask}
        </div>
      </div>
      <Logo />
    </AbsoluteFill>
  );
};

const Follow: React.FC = () => {
  const f = useCurrentFrame() - T;
  const s = spring({frame: f, fps: FPS, config: {damping: 12, stiffness: 160}});
  return (
    <AbsoluteFill style={{background: BG, justifyContent: 'center', alignItems: 'center'}}>
      <Grain />
      <div style={{position: 'relative', display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
      <Img src={staticFile('logo.png')} style={{height: 120, marginBottom: 60, transform: `scale(${s})`}} />
      <div style={{fontFamily: 'ID', fontWeight: 700, fontSize: 64, color: WHITE, textAlign: 'center'}}>Segue o</div>
      <div style={{fontFamily: 'ID', fontWeight: 900, fontSize: 80, color: GOLD, textAlign: 'center', marginTop: 10}}>@futestrelas2026 ⚽</div>
      </div>
    </AbsoluteFill>
  );
};

export const Reel: React.FC = () => (
  <AbsoluteFill style={{background: BG}}>
    <style>{fontFace}</style>
    {TL.map((s, k) => (
      <Sequence key={k} from={s.from} durationInFrames={s.len}>
        <Fade len={s.len} first={k === 0} last={k === TL.length - 1}>
          {s.kind === 'open' ? <Open /> : s.kind === 'card' ? <CardView i={s.i!} /> : s.kind === 'final' ? <FinalView /> : <Follow />}
        </Fade>
      </Sequence>
    ))}
  </AbsoluteFill>
);

export const Root: React.FC = () => (
  <Composition id="PeleMaradona" component={Reel} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920} />
);

// para conferência
export const DURATIONS = SEGS.map((s) => ({kind: s.kind, i: s.i, sec: s.dur / FPS}));
