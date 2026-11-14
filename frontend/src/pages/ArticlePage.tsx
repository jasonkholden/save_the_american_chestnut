import Markdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { Link, useParams } from 'react-router-dom'
import { api } from '../api'
import { isCitationHref, linkCitations } from '../citations'
import { ErrorMessage, Loading } from '../components/Status'
import { useFetch } from '../useFetch'
import { splitWidgets, WIDGETS } from '../widgets'

const markdownComponents = {
  a: ({ href, children }: { href?: string; children?: React.ReactNode }) =>
    isCitationHref(href) ? (
      <sup className="cite"><a href={href}>{children}</a></sup>
    ) : (
      <a href={href}>{children}</a>
    ),
}

export default function ArticlePage() {
  const { track = '', slug = '' } = useParams()
  const state = useFetch(() => api.page(track, slug), `${track}/${slug}`)
  if (state.status === 'loading') return <Loading />
  if (state.status === 'error') return <ErrorMessage error={state.error} />
  const p = state.data
  return (
    <article className="prose-wrap">
      <p className="crumb"><Link to={`/learn/${p.track}`}>Back to chapter list</Link></p>
      <h1>{p.title}</h1>
      {p.summary && <p className="lede">{p.summary}</p>}
      <div className="prose">
        {splitWidgets(p.body).map((chunk, i) => {
          if (i % 2 === 1) {
            const Widget = WIDGETS[chunk]
            return Widget ? <Widget key={i} /> : null
          }
          return (
            <Markdown key={i} remarkPlugins={[remarkGfm]} components={markdownComponents}>
              {linkCitations(chunk)}
            </Markdown>
          )
        })}
      </div>
      {p.references.length > 0 && (
        <section className="refs" aria-labelledby="refs-heading">
          <h2 id="refs-heading">Sources</h2>
          <ol>
            {p.references.map((r, i) => (
              <li key={i} id={`ref-${i + 1}`}>
                {r.url ? <a href={r.url}>{r.text}</a> : r.text}
              </li>
            ))}
          </ol>
        </section>
      )}
      <nav className="pager" aria-label="Chapters">
        {p.prev ? <Link to={`/learn/${p.track}/${p.prev.slug}`}>Previous: {p.prev.title}</Link> : <span />}
        {p.next && <Link to={`/learn/${p.track}/${p.next.slug}`}>Next: {p.next.title}</Link>}
      </nav>
    </article>
  )
}
