export interface PageMeta {
  track: string
  slug: string
  title: string
  summary: string
  order: number
}

export interface Reference {
  text: string
  url?: string
}

export interface Page extends PageMeta {
  body: string
  references: Reference[]
  prev: PageMeta | null
  next: PageMeta | null
}

export interface Track {
  slug: string
  title: string
  summary: string
  order: number
  pages: PageMeta[]
}

export interface Dataset {
  id: string
  name: string
  organism: string
  kind: string
  url: string
  access: string
  size?: string
  citation?: string
}

export interface AnalysisSummary {
  id: string
  title: string
  summary: string
  question: string
  generated: string
}

export interface Reproduce {
  source: string
  tests: string | null
  command: string
  steps: { text: string; code: string }[]
  inputs: { name: string; file: string; how: string }[]
  output: string
}

export interface Analysis extends AnalysisSummary {
  reproduce?: Reproduce
  method: string
  findings: string[]
  sources: { name: string; url: string }[]
  tables: Record<string, Record<string, string | number | null>[]>
}

export class NotFoundError extends Error {}

async function getJson<T>(path: string): Promise<T> {
  const res = await fetch(path)
  if (res.status === 404) throw new NotFoundError(path)
  if (!res.ok) throw new Error(`${path} returned ${res.status}`)
  return res.json() as Promise<T>
}

export const api = {
  tracks: () => getJson<Track[]>('/api/tracks'),
  track: (slug: string) => getJson<Track>(`/api/tracks/${encodeURIComponent(slug)}`),
  page: (track: string, slug: string) =>
    getJson<Page>(`/api/pages/${encodeURIComponent(track)}/${encodeURIComponent(slug)}`),
  datasets: () => getJson<Dataset[]>('/api/datasets'),
  analyses: () => getJson<AnalysisSummary[]>('/api/analyses'),
  source: (path: string) => getJson<{ path: string; text: string }>(`/api/source/${path.split('/').map(encodeURIComponent).join('/')}`),
  analysis: (id: string) => getJson<Analysis>(`/api/analyses/${encodeURIComponent(id)}`),
}
