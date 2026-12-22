// يعرض المصطلحات الواردة في حقل «المفاهيم» بالكتب ولا يلتقطها أي مفهوم في content/concepts.json
// الاستعمال (بعد node build.mjs): node tools/concept-gaps.mjs [أقل عدد كتب، الافتراضي 2]
import fs from 'node:fs';
const norm = s => s.toLowerCase().replace(/[\u064b-\u065f\u0670\u0640]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/\s+/g, ' ').trim();
const min = +process.argv[2] || 2;
const pats = JSON.parse(fs.readFileSync('content/concepts.json', 'utf8')).flatMap(c => [...c.patterns, c.en].map(norm));
const terms = new Map();
for (const f of fs.readdirSync('docs/books')) {
  const b = JSON.parse(fs.readFileSync('docs/books/' + f, 'utf8'));
  for (const ch of b.chapters) for (const fl of ch.fields.filter(x => x.key === 'concepts')) {
    for (const m of fl.text.matchAll(/\(([A-Za-z][A-Za-z0-9 ,'’\/-]{3,45})\)/g)) {
      const en = m[1].trim().toLowerCase();
      const ar = fl.text.slice(Math.max(0, m.index - 45), m.index).split(/[.،؛:\n)(]/).pop().trim();
      if (pats.some(p => en.includes(p) || norm(ar).includes(p))) continue;
      const t = terms.get(en) || { ar: new Set(), books: new Set() };
      t.ar.add(ar); t.books.add(b.id); terms.set(en, t);
    }
  }
}
const out = [...terms].filter(([, v]) => v.books.size >= min).sort((a, b) => b[1].books.size - a[1].books.size);
console.log(`مصطلحات غير مربوطة في ${min} كتب فأكثر: ${out.length}`);
for (const [en, v] of out) console.log(v.books.size, en, '|', [...v.ar].slice(0, 2).join(' / '));
