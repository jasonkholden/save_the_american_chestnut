import { useEffect, useMemo, useState } from 'react'
import { buildForest, END_YEAR, START_YEAR, treeState } from './forestModel'

// 400 marks x ~10 million trees = ~4 billion. Wide grid on desktop, square on phones.
const WIDE = { cols: 40, rows: 10 }
const NARROW = { cols: 20, rows: 20 }
const CELL = 20
const DURATION_MS = 6000

function prefersReducedMotion() {
  return typeof window !== 'undefined' &&
    window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
}

export default function GhostForest() {
  const [narrow, setNarrow] = useState(
    () => typeof window !== 'undefined' && !!window.matchMedia?.('(max-width: 600px)').matches,
  )
  useEffect(() => {
    const mq = window.matchMedia?.('(max-width: 600px)')
    if (!mq) return
    const onChange = () => setNarrow(mq.matches)
    mq.addEventListener('change', onChange)
    return () => mq.removeEventListener('change', onChange)
  }, [])
  const { cols: COLS, rows: ROWS } = narrow ? NARROW : WIDE
  const trees = useMemo(() => buildForest(COLS, ROWS), [COLS, ROWS])
  const [year, setYear] = useState(() => (prefersReducedMotion() ? END_YEAR : START_YEAR))

  useEffect(() => {
    if (prefersReducedMotion()) return
    let raf = 0
    let t0: number | null = null
    const delay = window.setTimeout(() => {
      const tick = (now: number) => {
        t0 ??= now
        const p = Math.min(1, (now - t0) / DURATION_MS)
        setYear(Math.round(START_YEAR + p * (END_YEAR - START_YEAR)))
        if (p < 1) raf = requestAnimationFrame(tick)
      }
      raf = requestAnimationFrame(tick)
    }, 900)
    return () => {
      window.clearTimeout(delay)
      cancelAnimationFrame(raf)
    }
  }, [])

  const dead = trees.filter((t) => treeState(t, year) !== 'alive').length
  const share = Math.round((dead / trees.length) * 100)

  return (
    <figure className="forest">
      <svg
        viewBox={`0 0 ${COLS * CELL} ${ROWS * CELL}`}
        role="img"
        aria-label={`A grid of ${trees.length} trees. By ${year}, blight has reached ${share}% of them.`}
      >
        {trees.map((t) => {
          const s = treeState(t, year)
          const x = t.col * CELL + CELL / 2
          const y = t.row * CELL + CELL / 2
          return (
            <g key={`${t.col}-${t.row}`} className={`tree tree--${s}`}>
              <line x1={x} y1={y + 2} x2={x} y2={y + 8} className="trunk" />
              {s === 'dead' ? (
                t.resprouts ? <circle cx={x} cy={y + 6} r={2.6} className="sprout" /> : null
              ) : (
                <circle cx={x} cy={y - 1} r={6.5} className="crown" />
              )}
            </g>
          )
        })}
      </svg>
      <figcaption>
        <span className="forest__year" aria-hidden="true">{year}</span>
        <span className="forest__legend">
          Each mark is about ten million trees. Blight was first seen in New York in 1904 and
          crossed the tree's entire range within about fifty years. Green sprouts are root
          collars that survived and sent up new shoots.
        </span>
      </figcaption>
    </figure>
  )
}
