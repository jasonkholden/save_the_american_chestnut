import { Link } from 'react-router-dom'
import { NotFoundError } from '../api'

export function Loading() {
  return <p className="status" role="status">Loading…</p>
}

export function ErrorMessage({ error }: { error: Error }) {
  if (error instanceof NotFoundError) {
    return (
      <div className="status">
        <h1>There's no page at this address</h1>
        <p><Link to="/">Go to the home page</Link> to find what you're looking for.</p>
      </div>
    )
  }
  return (
    <div className="status">
      <h1>The content server didn't respond</h1>
      <p>Check that the backend is running on port 8009, then reload. ({error.message})</p>
    </div>
  )
}
