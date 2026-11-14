import { api } from '../api'
import { ErrorMessage, Loading } from '../components/Status'
import { useFetch } from '../useFetch'

export default function ResearchPage() {
  const state = useFetch(api.datasets, 'datasets')
  return (
    <div className="prose-wrap">
      <h1>Research</h1>
      <p className="lede">
        Analyses of public chestnut genomic data. Every result here comes from a pipeline in the
        project's <code>analysis/</code> folder that anyone can rerun.
      </p>
      <h2>Datasets</h2>
      {state.status === 'loading' && <Loading />}
      {state.status === 'error' && <ErrorMessage error={state.error} />}
      {state.status === 'ok' && state.data.length === 0 && (
        <p>The dataset catalog is being assembled. Verified sources will be listed here.</p>
      )}
      {state.status === 'ok' && state.data.length > 0 && (
        <table className="datasets">
          <thead>
            <tr><th>Dataset</th><th>Organism</th><th>Type</th><th>Access</th></tr>
          </thead>
          <tbody>
            {state.data.map((d) => (
              <tr key={d.id}>
                <td><a href={d.url}>{d.name}</a></td>
                <td><i>{d.organism}</i></td>
                <td>{d.kind}</td>
                <td>{d.access}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  )
}
