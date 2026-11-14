import { useMemo, useState } from 'react'
import { useWidth } from '../useWidth'

export interface ChromRow {
  label: string
  chromosome: number
  length_mb: number
}

export interface PlotSeries {
  label: string
  name: string
  shape: 'circle' | 'square' | 'diamond'
}

const ROW = 34
const DODGE = 8 // vertical offset between series so overlapping values stay visible
const PAD = { top: 12, right: 20, bottom: 40, left: 52 }

export function Marker({ shape, x, y, i }: { shape: PlotSeries['shape']; x: number; y: number; i: number }) {
  const cls = `dot dot--s${i + 1}`
  if (shape === 'square') return <rect className={cls} x={x - 5} y={y - 5} width={10} height={10} rx={1.5} />
  if (shape === 'diamond')
    return <path className={cls} d={`M${x} ${y - 7}L${x + 7} ${y}L${x} ${y + 7}L${x - 7} ${y}Z`} />
  return <circle className={cls} cx={x} cy={y} r={5.5} />
}

/** One row per chromosome, one marker per assembly: shows whether lengths line up. */
export default function ChromosomeDotPlot({ rows, series }: { rows: ChromRow[]; series: PlotSeries[] }) {
  const [hover, setHover] = useState<number | null>(null)
  const [frameRef, WIDTH] = useWidth<HTMLDivElement>(720)
  const { chroms, byChrom, x, ticks } = useMemo(() => {
    const keep = rows.filter((r) => series.some((s) => s.label === r.label))
    const chroms = [...new Set(keep.map((r) => r.chromosome))].sort((a, b) => a - b)
    const byChrom = new Map<number, Map<string, number>>()
    for (const r of keep) {
      if (!byChrom.has(r.chromosome)) byChrom.set(r.chromosome, new Map())
      byChrom.get(r.chromosome)!.set(r.label, r.length_mb)
    }
    const vals = keep.map((r) => r.length_mb)
    const lo = Math.floor((Math.min(...vals) - 2) / 10) * 10
    const hi = Math.ceil((Math.max(...vals) + 2) / 10) * 10
    const x = (v: number) => PAD.left + ((v - lo) / (hi - lo)) * (WIDTH - PAD.left - PAD.right)
    const step = WIDTH < 480 ? 20 : 10
    const ticks: number[] = []
    for (let t = lo; t <= hi; t += step) ticks.push(t)
    return { chroms, byChrom, x, ticks }
  }, [rows, series, WIDTH])

  const height = PAD.top + chroms.length * ROW + PAD.bottom
  const yOf = (i: number) => PAD.top + i * ROW + ROW / 2
  const hoverRow = hover === null ? null : byChrom.get(chroms[hover])

  return (
    <figure className="dotplot">
      <ul className="legend" aria-label="Legend">
        {series.map((s, i) => (
          <li key={s.label}>
            <svg width="16" height="16" viewBox="-8 -8 16 16" aria-hidden="true">
              <Marker shape={s.shape} x={0} y={0} i={i} />
            </svg>
            {s.name}
          </li>
        ))}
      </ul>
      <div className="dotplot__frame" ref={frameRef}>
        <svg viewBox={`0 0 ${WIDTH} ${height}`} width={WIDTH} height={height} role="img"
          aria-label="Chromosome lengths in megabases for each assembly, by chromosome number. The table below has the values.">
          {ticks.map((t) => (
            <g key={t}>
              <line className="grid" x1={x(t)} x2={x(t)} y1={PAD.top} y2={height - PAD.bottom} />
              <text className="tick" x={x(t)} y={height - PAD.bottom + 18} textAnchor="middle">{t}</text>
            </g>
          ))}
          <text className="axis-title" x={(PAD.left + WIDTH - PAD.right) / 2} y={height - 4} textAnchor="middle">
            Chromosome length (Mb)
          </text>
          {chroms.map((c, i) => {
            const m = byChrom.get(c)!
            const vals = [...m.values()]
            return (
              <g key={c} onMouseEnter={() => setHover(i)} onMouseLeave={() => setHover(null)}>
                <rect className={`hit${hover === i ? ' hit--on' : ''}`} x={0} y={yOf(i) - ROW / 2} width={WIDTH} height={ROW} />
                <text className="tick" x={PAD.left - 14} y={yOf(i) + 4} textAnchor="end">Chr {c}</text>
                <line className="span" x1={x(Math.min(...vals))} x2={x(Math.max(...vals))} y1={yOf(i)} y2={yOf(i)} />
                {series.map((s, si) =>
                  m.has(s.label) ? <Marker key={s.label} shape={s.shape} x={x(m.get(s.label)!)} y={yOf(i) + (si - (series.length - 1) / 2) * DODGE} i={si} /> : null,
                )}
              </g>
            )
          })}
        </svg>
        {hover !== null && hoverRow && (
          <div className="tooltip" style={{ top: `${((yOf(hover) + ROW / 2) / height) * 100}%` }} role="status">
            <strong>Chromosome {chroms[hover]}</strong>
            {series.map((s) => (
              <span key={s.label}>{s.name}: {hoverRow.get(s.label)?.toFixed(1) ?? 'n/a'} Mb</span>
            ))}
          </div>
        )}
      </div>
    </figure>
  )
}
