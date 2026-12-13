// Builds tiny blurred previews (LQIP) for every photo so images never show blank while loading.
import sharp from 'sharp';
import { readdirSync, writeFileSync } from 'node:fs';
import { join, relative } from 'node:path';
const root = 'src/assets'; const out = {};
const walk = (d) => readdirSync(d, { withFileTypes: true }).flatMap((e) => e.isDirectory() ? walk(join(d, e.name)) : [join(d, e.name)]);
for (const f of walk(root).filter((f) => /\.(jpe?g|png|webp)$/i.test(f))) {
  const buf = await sharp(f).resize(24).blur(1.2).webp({ quality: 40 }).toBuffer();
  out[relative(root, f)] = `data:image/webp;base64,${buf.toString('base64')}`;
}
writeFileSync('src/lqip.json', JSON.stringify(out, null, 1));
console.log(Object.keys(out).length, 'previews', JSON.stringify(out).length, 'bytes');
