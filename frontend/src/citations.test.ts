import { expect, it } from 'vitest'
import { isCitationHref, linkCitations } from './citations'

it('rewrites single and grouped citations', () => {
  expect(linkCitations('A.[@1] B.[@1, 3]')).toBe('A.[\\[1\\]](#ref-1) B.[\\[1, 3\\]](#ref-1)')
})

it('leaves ordinary brackets alone', () => {
  expect(linkCitations('[link](x) [note] [@a]')).toBe('[link](x) [note] [@a]')
})

it('recognises citation hrefs', () => {
  expect(isCitationHref('#ref-2')).toBe(true)
  expect(isCitationHref('https://x.org')).toBe(false)
})
