import { useMemo, useState } from 'react'
import { useWidth } from '../useWidth'
import { Marker } from './ChromosomeDotPlot'

export interface StripPoint {
  row: string
  x: number
  group: string
}

export interface StripGroup {
  key: string
  name: string
  shape: 'circle' | 'square' | 'diamond'
}

const ROW = 26
const PAD = { top: 8, right: 16, bottom: 40, left: 44 }

/** Deterministic jitter in [-0.5, 0.5) so the plot doesn't reshuffle on every render. */
function jitter(i: number) {
  const s = Math.sin(i * 12.9898) * 43758.5453
  return s - Math.floor(s) - 0.5
}

/** One row per category (e.g. state), one mark per observation, plus the row median. */
export default function StripPlot({
  points, rows, groups, xLabel, rowLabel,
}: {
  points: StripPoint[]
  rows: { key: string; label: string; note?: string }[]
  groups: StripGroup[]
  xLabel: string
  rowLabel: (row: string, n: number, median: number) => string
}) {
  const [frameRef, width] = useWidth<HTMLDivElement>(720)
  const [hover, setHover] = useState<number | null>(null)
  const { x, ticks, byRow } = useMemo(() => {
    const xs = points.map((p) => p.x)
    const span = Math.max(...xs) - Math.min(...xs)
    const step = 10 ** Math.floor(Math.log10(span / 4))
    const nice = [1, 2, 5, 10].map((m) => m * step).find((s) => span / s <= (width < 480 ? 4 : 8))!
    const lo = Math.floor(Math.min(...xs) / nice) * nice
    const hi = Math.ceil(Math.max(...xs) / nice) * nice
    const x = (v: number) => PAD.left + ((v - lo) / (hi - lo)) * (width - PAD.left - PAD.right)
    const ticks: number[] = []
    for (let t = lo; t <= hi + 1e-9; t += nice) ticks.push(Math.round(t))
    const byRow = new Map<string, (StripPoint & { id: number; j: number })[]>()
    points.forEach((p, id) => byRow.set(p.row, [...(byRow.get(p.row) ?? []), { ...p, id, j: jitter(id) }]))
    return { x, ticks, byRow }
  }, [points, width])

  const height = PAD.top + rows.length * ROW + PAD.bottom
  const yOf = (i: number) => PAD.top + i * ROW + ROW / 2
  const median = (v: number[]) => {
    const s = [...v].sort((a, b) => a - b)
    return s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2
  }

  return (
    <figure className="dotplot">
      <ul className="legend" aria-label="Legend">
        {groups.map((g, i) => (
          <li key={g.key}>
            <svg width="16" height="16" viewBox="-8 -8 16 16" aria-hidden="true"><Marker shape={g.shape} x={0} y={0} i={i} /></svg>
            {g.name}
          </li>
        ))}
        <li><svg width="16" height="16" viewBox="-8 -8 16 16" aria-hidden="true"><line className="median" x1={0} x2={0} y1={-7} y2={7} /></svg>Median</li>
      </ul>
      <div className="dotplot__frame" ref={frameRef}>
        <svg viewBox={`0 0 ${width} ${height}`} width={width} height={height} role="img"
          aria-label={`${xLabel} for each observation, one row per category. The table below has the values.`}>
          {ticks.map((t) => (
            <g key={t}>
              <line className={t === 0 ? 'grid grid--zero' : 'grid'} x1={x(t)} x2={x(t)} y1={PAD.top} y2={height - PAD.bottom} />
              <text className="tick" x={x(t)} y={height - PAD.bottom + 18} textAnchor="middle">{t}</text>
            </g>
          ))}
          <text className="axis-title" x={(PAD.left + width - PAD.right) / 2} y={height - 4} textAnchor="middle">{xLabel}</text>
          {rows.map((r, i) => {
            const pts = byRow.get(r.key) ?? []
            const med = pts.length ? median(pts.map((p) => p.x)) : null
            return (
              <g key={r.key} onMouseEnter={() => setHover(i)} onMouseLeave={() => setHover(null)}>
                <rect className={`hit${hover === i ? ' hit--on' : ''}`} x={0} y={yOf(i) - ROW / 2} width={width} height={ROW} />
                <text className="tick" x={PAD.left - 10} y={yOf(i) + 4} textAnchor="end">{r.label}</text>
                {pts.map((p) => {
                  const gi = groups.findIndex((g) => g.key === p.group)
                  const cls = `dot dot--small dot--s${gi + 1}`
                  return <circle key={p.id} className={cls} cx={x(p.x)} cy={yOf(i) + p.j * (ROW - 10)} r={3.2} />
                })}
                {med !== null && <line className="median" x1={x(med)} x2={x(med)} y1={yOf(i) - ROW / 2 + 2} y2={yOf(i) + ROW / 2 - 2} />}
              </g>
            )
          })}
        </svg>
        {hover !== null && (() => {
          const r = rows[hover]
          const pts = byRow.get(r.key) ?? []
          return (
            <div className="tooltip" style={{ top: `${((yOf(hover) + ROW / 2) / height) * 100}%` }} role="status">
              {rowLabel(r.key, pts.length, median(pts.map((p) => p.x)))}
            </div>
          )
        })()}
      </div>
    </figure>
  )
}
