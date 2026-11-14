import { describe, expect, it } from 'vitest'
import {
  americanFraction, cross, GENERATIONS, mulberry32, pureTree, recombine, simulate, TOTAL_CM,
} from './backcrossModel'

const mean = (xs: number[]) => xs.reduce((a, b) => a + b, 0) / xs.length

describe('backcross model', () => {
  it('F1 is exactly half American', () => {
    const f1 = cross(pureTree('A'), pureTree('C'), mulberry32(1))
    expect(americanFraction(f1)).toBeCloseTo(0.5, 10)
  })

  it('recombined homologs keep full chromosome length and contiguous segments', () => {
    const rng = mulberry32(7)
    const f1 = cross(pureTree('A'), pureTree('C'), rng)
    for (let i = 0; i < 50; i++) {
      const h = recombine(f1[0], 186.8, rng)
      expect(h[0].start).toBe(0)
      expect(h[h.length - 1].end).toBeCloseTo(186.8)
      h.slice(1).forEach((s, j) => {
        expect(s.start).toBe(h[j].end)
        expect(s.origin).not.toBe(h[j].origin)
      })
    }
  })

  it('generation means match Mendelian expectations', () => {
    const gens = simulate(400, 42)
    gens.forEach((pop, i) => {
      expect(mean(pop.map(americanFraction))).toBeCloseTo(GENERATIONS[i].expected, 1)
    })
  })

  it('backcrossing shrinks variation between siblings relative to the mean', () => {
    const gens = simulate(400, 3)
    const sd = (xs: number[]) => Math.sqrt(mean(xs.map((x) => (x - mean(xs)) ** 2)))
    const bc1 = gens[1].map(americanFraction)
    const bc3 = gens[3].map(americanFraction)
    expect(sd(bc3)).toBeLessThan(sd(bc1))
    expect(Math.min(...bc3)).toBeGreaterThan(0.75)
  })

  it('uses the published map length', () => {
    expect(TOTAL_CM).toBeCloseTo(1407.9, 1)
  })
})
