/**
 * Simulates American × Chinese chestnut backcross breeding with realistic recombination.
 *
 * Chromosome genetic lengths (cM) are the average of the two parental maps published with
 * Sandercock et al. 2024 (Zenodo 10.5281/zenodo.10676843, gmbigxhorn.jtl.map.2022.csv).
 * Crossovers follow the Haldane model: Poisson-distributed count, uniform positions.
 */
export const MAP_CM = [186.8, 102.4, 132.3, 108.5, 115.1, 121.1, 112.6, 103.0, 114.2, 93.5, 116.2, 102.2]
export const TOTAL_CM = MAP_CM.reduce((a, b) => a + b, 0)

export type Origin = 'A' | 'C' // American or Chinese
export interface Segment { start: number; end: number; origin: Origin } // positions in cM
export type Homolog = Segment[]
export type Tree = [Homolog, Homolog][] // 12 chromosome pairs

export type Rng = () => number

export function mulberry32(seed: number): Rng {
  let a = seed >>> 0
  return () => {
    a = (a + 0x6d2b79f5) >>> 0
    let t = a
    t = Math.imul(t ^ (t >>> 15), t | 1)
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61)
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}

function poisson(lambda: number, rng: Rng): number {
  const l = Math.exp(-lambda)
  let k = 0
  let p = 1
  do { k++; p *= rng() } while (p > l)
  return k - 1
}

export function pureTree(origin: Origin): Tree {
  return MAP_CM.map((len) => [[{ start: 0, end: len, origin }], [{ start: 0, end: len, origin }]])
}

/** Origin of a homolog at position x. */
function originAt(h: Homolog, x: number): Origin {
  for (const s of h) if (x < s.end) return s.origin
  return h[h.length - 1].origin
}

/** Merge adjacent segments of the same origin. */
function compact(segs: Homolog): Homolog {
  const out: Homolog = []
  for (const s of segs) {
    const last = out[out.length - 1]
    if (last && last.origin === s.origin) last.end = s.end
    else out.push({ ...s })
  }
  return out
}

/** One gamete's copy of chromosome c: recombine the parent's two homologs. */
export function recombine(pair: [Homolog, Homolog], len: number, rng: Rng): Homolog {
  const cuts = Array.from({ length: poisson(len / 100, rng) }, () => rng() * len).sort((a, b) => a - b)
  const bounds = new Set<number>([0, len, ...cuts])
  for (const h of pair) for (const s of h) { bounds.add(s.start); bounds.add(s.end) }
  const pts = [...bounds].sort((a, b) => a - b)
  let which = rng() < 0.5 ? 0 : 1
  let ci = 0
  const segs: Homolog = []
  for (let i = 0; i < pts.length - 1; i++) {
    const [a, b] = [pts[i], pts[i + 1]]
    while (ci < cuts.length && cuts[ci] <= a) { which = 1 - which; ci++ }
    segs.push({ start: a, end: b, origin: originAt(pair[which], (a + b) / 2) })
  }
  return compact(segs)
}

export function cross(mother: Tree, father: Tree, rng: Rng): Tree {
  return MAP_CM.map((len, c) => [recombine(mother[c], len, rng), recombine(father[c], len, rng)])
}

export function americanFraction(tree: Tree): number {
  let a = 0
  for (const pair of tree) for (const h of pair) for (const s of h) if (s.origin === 'A') a += s.end - s.start
  return a / (2 * TOTAL_CM)
}

export interface Generation {
  key: string
  name: string
  how: string
  expected: number
}

export const GENERATIONS: Generation[] = [
  { key: 'F1', name: 'F1', how: 'American × Chinese', expected: 0.5 },
  { key: 'BC1', name: 'BC1', how: 'F1 × American', expected: 0.75 },
  { key: 'BC2', name: 'BC2', how: 'BC1 × American', expected: 0.875 },
  { key: 'BC3', name: 'BC3', how: 'BC2 × American', expected: 0.9375 },
  { key: 'BC3F2', name: 'BC3F2', how: 'BC3 × BC3', expected: 0.9375 },
  { key: 'BC3F3', name: 'BC3F3', how: 'BC3F2 × BC3F2', expected: 0.9375 },
]

/** Simulate every generation, `n` trees each. Parents are drawn at random from the previous one. */
export function simulate(n: number, seed: number): Tree[][] {
  const rng = mulberry32(seed)
  const american = pureTree('A')
  const chinese = pureTree('C')
  const pick = (pop: Tree[]) => pop[Math.floor(rng() * pop.length)]
  const gens: Tree[][] = []
  let prev: Tree[] = []
  for (const g of GENERATIONS) {
    const pop: Tree[] = []
    for (let i = 0; i < n; i++) {
      if (g.key === 'F1') pop.push(cross(american, chinese, rng))
      else if (g.key.startsWith('BC') && !g.key.includes('F')) pop.push(cross(pick(prev), american, rng))
      else pop.push(cross(pick(prev), pick(prev), rng))
    }
    gens.push(pop)
    prev = pop
  }
  return gens
}

export function quantile(sorted: number[], q: number): number {
  const i = (sorted.length - 1) * q
  const lo = Math.floor(i)
  return sorted[lo] + (sorted[Math.ceil(i)] - sorted[lo]) * (i - lo)
}
