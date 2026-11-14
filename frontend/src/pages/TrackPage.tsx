import { Link, useParams } from 'react-router-dom'
import { api } from '../api'
import { ErrorMessage, Loading } from '../components/Status'
import { useFetch } from '../useFetch'

export default function TrackPage() {
  const { track = '' } = useParams()
  const state = useFetch(() => api.track(track), track)
  if (state.status === 'loading') return <Loading />
  if (state.status === 'error') return <ErrorMessage error={state.error} />
  const t = state.data
  return (
    <div className="prose-wrap">
      <h1>{t.title}</h1>
      <p className="lede">{t.summary}</p>
      {t.pages.length === 0 ? (
        <p>Chapters for this section are being written.</p>
      ) : (
        <ol className="chapters">
          {t.pages.map((p) => (
            <li key={p.slug}>
              <Link to={`/learn/${t.slug}/${p.slug}`}>{p.title}</Link>
              {p.summary && <p>{p.summary}</p>}
            </li>
          ))}
        </ol>
      )}
    </div>
  )
}
