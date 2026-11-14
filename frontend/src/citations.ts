/**
 * Content cites sources as [@1] or [@1,2]; numbers index the page's `references` list.
 * We rewrite them to plain Markdown links (#ref-N) before rendering, so there is one
 * source list per page and no footnote machinery.
 */
const CITE_RE = /\[@(\d+(?:\s*,\s*\d+)*)\]/g

export function linkCitations(markdown: string): string {
  return markdown.replace(CITE_RE, (_, nums: string) => {
    const ids = nums.split(',').map((n) => n.trim())
    return `[\\[${ids.join(', ')}\\]](#ref-${ids[0]})`
  })
}

export const isCitationHref = (href?: string) => !!href && /^#ref-\d+$/.test(href)
