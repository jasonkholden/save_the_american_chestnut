/**
 * Model for the hero animation: a grid of trees that blight reaches over time.
 * The blight starts in the north-east corner (New York, 1904) and reaches the far
 * south-west corner of the range by about 1950. A small share of killed trees
 * resprout from the surviving root collar, as real chestnuts do.
 */
export const START_YEAR = 1904
export const END_YEAR = 1950

export interface Tree {
  col: number
  row: number
  deathYear: number
  resprouts: boolean
}

/** Small deterministic PRNG so the forest looks the same on every render. */
export function mulberry32(seed: number): () => number {
  let a = seed >>> 0
  return () => {
    a = (a + 0x6d2b79f5) >>> 0
    let t = a
    t = Math.imul(t ^ (t >>> 15), t | 1)
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61)
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}

export function buildForest(cols: number, rows: number, seed = 1904): Tree[] {
  const rand = mulberry32(seed)
  const maxDist = Math.hypot(cols - 1, rows - 1) || 1
  const span = END_YEAR - START_YEAR
  const trees: Tree[] = []
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      // Distance from the north-east (top-right) corner, 0..1.
      const d = Math.hypot(cols - 1 - col, row) / maxDist
      const jitter = (rand() - 0.5) * 0.18
      const t = Math.min(1, Math.max(0, d + jitter))
      trees.push({
        col,
        row,
        deathYear: START_YEAR + Math.round(t * (span - 2)),
        resprouts: rand() < 0.14,
      })
    }
  }
  return trees
}

export type TreeState = 'alive' | 'front' | 'dead'

export function treeState(tree: Tree, year: number): TreeState {
  if (year < tree.deathYear) return 'alive'
  if (year < tree.deathYear + 2) return 'front'
  return 'dead'
}
