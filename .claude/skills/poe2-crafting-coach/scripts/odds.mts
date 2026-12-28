// Πιθανότητες και κόστος ενός craft, από τον υπολογιστή του POE2_HTC.
//   bash odds.sh mods Boots_int [φίλτρο]     τα modifiers μιας βάσης, με tiers και ilvl
//   bash odds.sh bases                       τα ονόματα των βάσεων
//   bash odds.sh craft '<json>'              ένα craft από λευκή βάση ή από item που κρατάς
//     {"base":"Boots_int","level":65,"baseCost":1,"want":[["MovementVelocity",1],["IncreasedLife",3]],"exclude":[]}
//     want: [modifier, χειρότερο δεκτό tier, θέση]. Ίδια θέση = εναλλακτικά. Τα tiers μετράνε στα δεδομένα από T1.
//     have: {"rarity":"magic","prefixes":[["MovementVelocity",1]],"suffixes":[]} για Magic ή Rare που αγοράζεις
import { pathToFileURL } from 'node:url';
const root = pathToFileURL(process.cwd() + '/').href;
const load = (p: string) => import(root + p);
const { loadShippedPatch, SHIPPED_PATCH_DIR } = await load('packages/engine/src/loadPatch.ts');
const { loadPrices } = await load('packages/optimizer/src/loadPrices.ts');
const { runSolve } = await load('src/lib/solve.ts');
const { limitsFor } = await load('src/lib/searchEffort.ts');
const { mainLine } = await load('src/lib/policyPath.ts');
// Το POE2_HTC βάζει 55 στα Greater Transmutation/Augmentation. Το κείμενο του orb (poe2db) και το Maxroll λένε 44.
const { CURRENCY_FLOOR } = await load('packages/engine/src/types.ts');
CURRENCY_FLOOR.transmute.greater = 44;
CURRENCY_FLOOR.augment.greater = 44;
const data = loadShippedPatch(SHIPPED_PATCH_DIR);
const eng = { data, prices: loadPrices(SHIPPED_PATCH_DIR) };
const [mode, arg, filter] = process.argv.slice(2);
const mods = [...data.mods.values()] as any[];

if (mode === 'bases') {
  console.log([...new Set(mods.map((m) => m.id.split('/')[0]))].sort().join(' '));
} else if (mode === 'mods') {
  for (const m of mods.filter((m) => m.id.startsWith(arg + '/') && (!filter || (m.id + m.text).toLowerCase().includes(filter.toLowerCase())))) {
    const n = m.tiers.length;
    console.log(`${m.id.split('/')[1]} [${m.source} ${m.type}] ${m.text}`);
    console.log('   ' + m.tiers.map((t: any, i: number) => `T${n - i}:${JSON.stringify(t.ranges)}@${t.ilvl} w${t.weight}`).reverse().slice(0, 6).join('  '));
  }
} else if (mode === 'craft') {
  const c = JSON.parse(arg!);
  const id = (x: string) => {
    const full = x.includes('/') ? x : `${c.base}/${x}`;
    if (!data.mods.has(full)) throw new Error(`Άγνωστο modifier: ${full}`);
    return full;
  };
  const targets = c.want.map(([m, t, slot]: any) => ({ modId: id(m), tierDisplay: t, ...(slot === undefined ? {} : { slot }) }));
  const ask = {
    targets, baseCost: c.baseCost, uses: true, effort: limitsFor('standard'),
    ...(c.exclude ? { excluded: c.exclude } : {}),
  };
  const held = c.have && {
    baseId: c.base, level: c.level, rarity: c.have.rarity,
    prefixes: (c.have.prefixes ?? []).map(([m, t]: any) => ({ modId: id(m), tierDisplay: t })),
    suffixes: (c.have.suffixes ?? []).map(([m, t]: any) => ({ modId: id(m), tierDisplay: t })),
  };
  const m = runSolve(eng, held ? { kind: 'item', item: held, another: c.baseCost, ...ask }
    : { kind: 'lab', from: { baseId: c.base, level: c.level }, ...ask }).markov;
  if (!m.applicable || !m.feasible) { console.log('ΔΕΝ ΒΓΑΙΝΕΙ:', m.reason); process.exit(1); }
  const bases = m.restarts === undefined ? undefined : 1 + m.restarts;
  const sign = m.bound === 'exact' ? '' : m.bound === 'upper' ? '≤ ' : '≥ ';
  console.log(`κόστος ανά έτοιμο item: ${sign}${m.expectedCost.toFixed(1)} ex`);
  if (bases) console.log(`βάσεις ανά έτοιμο: ${bases.toFixed(2)} | επιτυχία ανά βάση: ${(100 / bases).toFixed(1)}% | κόστος ανά βάση: ${(m.expectedCost / bases).toFixed(1)} ex`);
  if (m.assumedOdds) console.log(`ΠΡΟΣΟΧΗ: πιθανότητες εν μέρει εκτιμήσεις (${JSON.stringify(m.assumedFrom)})`);
  console.log('υλικά ανά έτοιμο:', (m.uses ?? []).map((u: any) => `${u.count.toFixed(2)}x ${u.label}`).join(', '));
  const pct = (x: number) => (100 * x).toFixed(1) + '%';
  mainLine(m).steps.forEach((s: any, k: number) => {
    const got = s.changes.gained.length ? `βγαίνει ${s.changes.gained.join(' + ')}` : 'προχωράει';
    const more = [s.lands ? `τελειώνει αλλού ${pct(s.lands)}` : '', s.repeats ? `ξαναπαίζεται ${pct(s.repeats)}` : '', s.brick ? `χειροτερεύει ${pct(s.brick)}` : ''].filter(Boolean);
    console.log(`  ${k + 1}. ${s.action} (${(s.node.actionCost ?? 0).toFixed(1)} ex): ${got}, ${pct(s.advance)}${more.length ? ' | ' + more.join(', ') : ''}`);
  });
} else { console.log('Χρήση: bases | mods <βάση> [φίλτρο] | craft <json>'); process.exit(2); }
