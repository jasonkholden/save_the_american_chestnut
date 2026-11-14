import { Link } from 'react-router-dom'
import { api } from '../api'
import { ErrorMessage, Loading } from '../components/Status'
import { useFetch } from '../useFetch'

export default function ResearchPage() {
  const analyses = useFetch(api.analyses, 'analyses')
  const datasets = useFetch(api.datasets, 'datasets')
  return (
    <div className="prose-wrap">
      <h1>Research</h1>
      <p className="lede">
        Analyses of public chestnut genomic data. Each result comes from a pipeline in the
        project's <code>analysis/</code> folder that anyone can rerun.
      </p>

      <h2>Analyses</h2>
      {analyses.status === 'loading' && <Loading />}
      {analyses.status === 'error' && <ErrorMessage error={analyses.error} />}
      {analyses.status === 'ok' && analyses.data.length === 0 && <p>No analyses have been published yet.</p>}
      {analyses.status === 'ok' && analyses.data.length > 0 && (
        <ul className="analyses">
          {analyses.data.map((a) => (
            <li key={a.id}>
              <Link to={`/research/${a.id}`}>{a.title}</Link>
              <p>{a.question}</p>
            </li>
          ))}
        </ul>
      )}

      <h2>Datasets</h2>
      {datasets.status === 'loading' && <Loading />}
      {datasets.status === 'error' && <ErrorMessage error={datasets.error} />}
      {datasets.status === 'ok' && datasets.data.length === 0 && (
        <p>The dataset catalog is being assembled. Verified sources will be listed here.</p>
      )}
      {datasets.status === 'ok' && datasets.data.length > 0 && (
        <div className="table-scroll">
          <table className="data">
            <thead>
              <tr><th scope="col">Dataset</th><th scope="col">Organism</th><th scope="col">Type</th><th scope="col">Size</th><th scope="col">Access</th></tr>
            </thead>
            <tbody>
              {datasets.data.map((d) => (
                <tr key={d.id}>
                  <td><a href={d.url}>{d.name}</a>{d.citation && <div className="cell-note">{d.citation}</div>}</td>
                  <td><i>{d.organism}</i></td>
                  <td>{d.kind}</td>
                  <td>{d.size ?? '—'}</td>
                  <td>{d.access}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}
