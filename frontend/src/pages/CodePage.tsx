import { Link, useParams } from 'react-router-dom'
import { api } from '../api'
import { ErrorMessage, Loading } from '../components/Status'
import { useFetch } from '../useFetch'

/** Read-only view of an analysis source file, with line numbers for reference. */
export default function CodePage() {
  const path = useParams()['*'] ?? ''
  const state = useFetch(() => api.source(path), path)
  if (state.status === 'loading') return <Loading />
  if (state.status === 'error') return <ErrorMessage error={state.error} />
  const lines = state.data.text.replace(/\n$/, '').split('\n')
  return (
    <article className="code-page">
      <p className="crumb"><Link to="/research">Back to research</Link></p>
      <h1 className="code-page__title"><code>{state.data.path}</code></h1>
      <p className="meta">{lines.length} lines · Python · part of the project's <code>analysis/</code> package</p>
      <pre className="code"><code>
        {lines.map((l, i) => (
          <span key={i} className="code__line" id={`L${i + 1}`}>
            <a className="code__num" href={`#L${i + 1}`} aria-hidden="true">{i + 1}</a>{l || ' '}{'\n'}
          </span>
        ))}
      </code></pre>
    </article>
  )
}
