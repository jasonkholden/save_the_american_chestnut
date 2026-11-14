import { Link } from 'react-router-dom'
import { api } from '../api'
import GhostForest from '../components/GhostForest'
import { ErrorMessage, Loading } from '../components/Status'
import { useFetch } from '../useFetch'

export default function Home() {
  const tracks = useFetch(api.tracks, 'tracks')
  return (
    <>
      <section className="hero">
        <h1>Four billion trees, gone from the eastern forest in a lifetime.</h1>
        <p className="lede">
          The American chestnut was one of the most common trees from Maine to Georgia until an
          imported fungus killed nearly all of them. Its roots are still alive. This site
          explains how it happened and how genetics could bring it back.
        </p>
        <GhostForest />
      </section>

      <section className="trail" aria-labelledby="trail-heading">
        <h2 id="trail-heading">Follow the story from the forest to the genome</h2>
        {tracks.status === 'loading' && <Loading />}
        {tracks.status === 'error' && <ErrorMessage error={tracks.error} />}
        {tracks.status === 'ok' && (
          <ol className="trail__steps">
            {tracks.data.map((t) => (
              <li key={t.slug}>
                <Link to={`/learn/${t.slug}`}>
                  <h3>{t.title}</h3>
                  <p>{t.summary}</p>
                  <span className="trail__count">
                    {t.pages.length === 0
                      ? 'Being written'
                      : `${t.pages.length} ${t.pages.length === 1 ? 'chapter' : 'chapters'}`}
                  </span>
                </Link>
              </li>
            ))}
            <li>
              <Link to="/research">
                <h3>Research</h3>
                <p>Open analyses of chestnut genomes, built on public data you can rerun yourself.</p>
              </Link>
            </li>
          </ol>
        )}
      </section>
    </>
  )
}
