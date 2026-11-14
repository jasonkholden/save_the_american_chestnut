import { describe, expect, it } from 'vitest'
import { buildForest, END_YEAR, START_YEAR, treeState } from './forestModel'

describe('buildForest', () => {
  const trees = buildForest(40, 10)

  it('is deterministic for a seed', () => {
    expect(buildForest(40, 10)).toEqual(trees)
  })

  it('keeps every death year within the epidemic window', () => {
    for (const t of trees) {
      expect(t.deathYear).toBeGreaterThanOrEqual(START_YEAR)
      expect(t.deathYear).toBeLessThanOrEqual(END_YEAR - 2)
    }
  })

  it('spreads from the north-east corner', () => {
    const ne = trees.find((t) => t.col === 39 && t.row === 0)!
    const sw = trees.find((t) => t.col === 0 && t.row === 9)!
    expect(ne.deathYear).toBeLessThan(sw.deathYear)
  })

  it('has every tree dead by the end year', () => {
    expect(trees.every((t) => treeState(t, END_YEAR) === 'dead')).toBe(true)
  })

  it('has every tree alive before the start', () => {
    expect(trees.every((t) => treeState(t, START_YEAR - 1) === 'alive')).toBe(true)
  })
})
