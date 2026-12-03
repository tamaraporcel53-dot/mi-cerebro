// Props de un video orgánico a partir de la plantilla del anuncio 02 (sin cierre de landing).
// uso: node organico_props.mjs <carpeta, ej. organico4> <prefijo slug, ej. org4> ID:musica [ID:musica ...]
import fs from 'fs';
import { execSync } from 'child_process';
const A = 'C:/Users/Tamara/Documents/mi-cerebro/OUTPUTS/lanzamientos/retrato-mascota-aguja-magica/anuncios';
const M = 'C:/Users/Tamara/Kit-Reels/motor-remotion';
const [, , DIR, PRE, ...items] = process.argv;
const dur = (f) => parseFloat(execSync(`ffprobe -v quiet -show_entries format=duration -of csv=p=0 "${f}"`).toString());
// Scribe pasa el voseo a neutro y a veces pone comillas: se corrige acá.
const VOS = { tejes: 'tejés', armas: 'armás', clavas: 'clavás', haces: 'hacés', calcas: 'calcás', pasas: 'pasás', rellenas: 'rellenás', bordas: 'bordás', tenes: 'tenés', podes: 'podés', elegis: 'elegís', empujas: 'empujás', queres: 'querés', sabes: 'sabés', pones: 'ponés', usa: 'usá', regalate: 'regalate', 'regálate': 'regalate', imaginate: 'imaginate' };
const fix = (t) => t.replace(/["“”]/g, '').replace(/^([¿¡]?)([A-Za-zÁÉÍÓÚáéíóúñÑ]+)(.*)$/, (m, a, w, b) => {
  const r = VOS[w.toLowerCase()]; if (!r) return m;
  return a + (w[0] === w[0].toUpperCase() ? r[0].toUpperCase() + r.slice(1) : r) + b;
});
const tpl = JSON.parse(fs.readFileSync(`${M}/props/mascota-02.json`, 'utf8'));
for (const it of items) {
  const [n, mus] = it.split(':');
  const slug = `mascota-${PRE}-${n}`;
  const pub = `${M}/public/reels/${slug}`;
  fs.mkdirSync(pub, { recursive: true });
  fs.copyFileSync(`${A}/${DIR}/base/${n}/base.mp4`, `${pub}/base.mp4`);
  const base = dur(`${pub}/base.mp4`);
  execSync(`ffmpeg -loglevel error -y -i "${A}/musica/${mus}.mp3" -t ${base + 0.2} -af "afade=t=in:d=0.3,afade=t=out:st=${(base - 0.6).toFixed(2)}:d=0.6" "${pub}/music.mp3"`);
  const vol = execSync(`node "${M}/scripts/music-vol.mjs" --music "${pub}/music.mp3" --voice "${A}/${DIR}/audios/${n}.mp3"`).toString();
  const v = parseFloat((vol.match(/volume\s*=\s*([0-9.]+)/) || [])[1]);
  const cap = JSON.parse(fs.readFileSync(`${A}/${DIR}/captions/${n}.json`, 'utf8'));
  const p = JSON.parse(JSON.stringify(tpl));
  p.videoSrc = `reels/${slug}/base.mp4`;
  p.music = { src: `reels/${slug}/music.mp3`, volume: Number.isFinite(v) ? v : 0.4 };
  p.durationSeconds = base;
  p.words = cap.words.filter((w) => w.type === 'word').map((w) => ({ text: fix(w.text), start: w.start, end: w.end }));
  p.scenes = [];
  fs.writeFileSync(`${M}/props/${slug}.json`, JSON.stringify(p, null, 1));
  console.log(n, 'base', base.toFixed(2), 'musica', mus, 'vol', p.music.volume, '|', p.words.map((w) => w.text).join(' '));
}
