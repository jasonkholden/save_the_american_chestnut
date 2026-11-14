import { useMemo, useState } from 'react'
import { useWidth } from '../useWidth'

export interface TradeoffPoint { american: number; blightindex: number }
export interface Band {
  band: string; band_lo: number; band_hi: number; trees: number
  median: number; p90: number; share_halfway: number
}

const PAD = { top: 16, right: 16, bottom: 44, left: 48 }

/** Scatter of every tree plus per-band median and 90th-percentile lines. */
export default function TradeoffPlot({ points, bands }: { points: TradeoffPoint[]; bands: Band[] }) {
  const [frameRef, width] = useWidth<HTMLDivElement>(720)
  const [hover, setHover] = useState<number | null>(null)
  const height = Math.round(Math.min(440, Math.max(300, width * 0.55)))
  const { x, y, yTicks } = useMemo(() => {
    const yLo = -40
    const yHi = 160
    const x = (v: number) => PAD.left + ((v - 0.4) / 0.6) * (width - PAD.left - PAD.right)
    const y = (v: number) => PAD.top + (1 - (v - yLo) / (yHi - yLo)) * (height - PAD.top - PAD.bottom)
    return { x, y, yTicks: [-40, 0, 40, 80, 120, 160] }
  }, [width, height])
  const shown = points.filter((p) => p.american >= 0.4)
  const mid = (b: Band) => (b.band_lo + b.band_hi) / 2
  const visibleBands = bands.filter((b) => b.band_lo >= 0.4 || b.band_hi > 0.4)
  const line = (key: 'median' | 'p90') =>
    visibleBands.map((b, i) => `${i ? 'L' : 'M'}${x(Math.max(0.45, mid(b)))} ${y(b[key])}`).join('')

  return (
    <figure className="dotplot">
      <ul className="legend" aria-label="Legend">
        <li><span className="swatch swatch--pt" />One tree</li>
        <li><svg width="22" height="10" aria-hidden="true"><line className="line line--s1" x1="1" x2="21" y1="5" y2="5" /></svg>Median tree</li>
        <li><svg width="22" height="10" aria-hidden="true"><line className="line line--s2" x1="1" x2="21" y1="5" y2="5" /></svg>Top 10% (90th percentile)</li>
      </ul>
      <div className="dotplot__frame" ref={frameRef}>
        <svg viewBox={`0 0 ${width} ${height}`} width={width} height={height} role="img"
          aria-label="Blight resistance breeding value against American ancestry for each hybrid tree, with median and 90th percentile lines by ancestry band. The table below has the values.">
          {yTicks.map((t) => (
            <g key={t}>
              <line className={t === 0 || t === 100 ? 'grid' : 'grid'} x1={PAD.left} x2={width - PAD.right} y1={y(t)} y2={y(t)} />
              <text className="tick" x={PAD.left - 8} y={y(t) + 4} textAnchor="end">{t}</text>
            </g>
          ))}
          {[0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1].map((t) => (
            <text key={t} className="tick" x={x(t)} y={height - PAD.bottom + 18} textAnchor="middle">{Math.round(t * 100)}%</text>
          ))}
          <text className="axis-title" x={(PAD.left + width - PAD.right) / 2} y={height - 6} textAnchor="middle">American ancestry</text>
          <text className="axis-title" transform={`translate(12 ${(PAD.top + height - PAD.bottom) / 2}) rotate(-90)`} textAnchor="middle">Blight resistance</text>
          {[{ v: 0, t: 'American average' }, { v: 100, t: 'Chinese average' }].map((r) => (
            <g key={r.v}>
              <line className="ref" x1={PAD.left} x2={width - PAD.right} y1={y(r.v)} y2={y(r.v)} />
              <text className="ref-label" x={PAD.left + 6} y={y(r.v) + 16} textAnchor="start">{r.t}</text>
            </g>
          ))}
          {shown.map((p, i) => <circle key={i} className="pt" cx={x(p.american)} cy={y(p.blightindex)} r={2} />)}
          <path className="line line--s1" d={line('median')} />
          <path className="line line--s2" d={line('p90')} />
          {visibleBands.map((b, i) => (
            <rect key={b.band} className={`hit${hover === i ? ' hit--band' : ''}`}
              x={x(Math.max(0.4, b.band_lo))} width={x(b.band_hi) - x(Math.max(0.4, b.band_lo))}
              y={PAD.top} height={height - PAD.top - PAD.bottom}
              onMouseEnter={() => setHover(i)} onMouseLeave={() => setHover(null)} />
          ))}
        </svg>
        {hover !== null && (() => {
          const b = visibleBands[hover]
          return (
            <div className="tooltip tooltip--top" role="status">
              <strong>{b.band} American · {b.trees.toLocaleString()} trees</strong>
              <span>Median: {b.median.toFixed(0)}</span>
              <span>Top 10% at least: {b.p90.toFixed(0)}</span>
              <span>Halfway to Chinese (50+): {(b.share_halfway * 100).toFixed(0)}% of trees</span>
            </div>
          )
        })()}
      </div>
    </figure>
  )
}
