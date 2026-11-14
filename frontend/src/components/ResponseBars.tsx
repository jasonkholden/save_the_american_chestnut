import { useState } from 'react'
import { useWidth } from '../useWidth'

export interface ResponseRow { species: string; timepoint: string; up: number; down: number }

const PAD = { top: 20, right: 12, bottom: 56, left: 56 }
const NAMES: Record<string, string> = { mollissima: 'Chinese', dentata: 'American' }

function bar(x: number, y0: number, y1: number, w: number) {
  // Rounded at the end away from the baseline, square at the baseline.
  const r = Math.min(4, w / 2, Math.abs(y1 - y0))
  if (y1 < y0) return `M${x} ${y0}V${y1 + r}Q${x} ${y1} ${x + r} ${y1}H${x + w - r}Q${x + w} ${y1} ${x + w} ${y1 + r}V${y0}Z`
  return `M${x} ${y0}V${y1 - r}Q${x} ${y1} ${x + r} ${y1}H${x + w - r}Q${x + w} ${y1} ${x + w} ${y1 - r}V${y0}Z`
}

/** Genes switched up (above zero) and down (below) for each species and time point. */
export default function ResponseBars({ rows }: { rows: ResponseRow[] }) {
  const [frameRef, width] = useWidth<HTMLDivElement>(640)
  const [hover, setHover] = useState<number | null>(null)
  const height = 320
  const max = Math.ceil(Math.max(...rows.flatMap((r) => [r.up, r.down])) / 1000) * 1000
  const y = (v: number) => PAD.top + ((max - v) / (2 * max)) * (height - PAD.top - PAD.bottom)
  const order = ['3dpi', '10dpi'].flatMap((tp) => ['mollissima', 'dentata'].map((sp) => rows.find((r) => r.species === sp && r.timepoint === tp)!))
  const slot = (width - PAD.left - PAD.right) / order.length
  const bw = Math.min(56, slot * 0.55)
  const ticks = [-max, -max / 2, 0, max / 2, max]
  return (
    <figure className="dotplot">
      <ul className="legend" aria-label="Legend">
        <li><span className="swatch swatch--up" />Switched up</li>
        <li><span className="swatch swatch--down" />Switched down</li>
      </ul>
      <div className="dotplot__frame" ref={frameRef}>
        <svg viewBox={`0 0 ${width} ${height}`} width={width} height={height} role="img"
          aria-label="Number of genes switched up and down by blight inoculation, for Chinese and American chestnut at 3 and 10 days. The table below has the values.">
          {ticks.map((t) => (
            <g key={t}>
              <line className={t === 0 ? 'axis-zero' : 'grid'} x1={PAD.left} x2={width - PAD.right} y1={y(t)} y2={y(t)} />
              <text className="tick" x={PAD.left - 8} y={y(t) + 4} textAnchor="end">{Math.abs(t).toLocaleString()}</text>
            </g>
          ))}
          {order.map((r, i) => {
            const cx = PAD.left + slot * i + slot / 2
            return (
              <g key={`${r.species}${r.timepoint}`} onMouseEnter={() => setHover(i)} onMouseLeave={() => setHover(null)}>
                <rect className={`hit${hover === i ? ' hit--band' : ''}`} x={cx - slot / 2} y={PAD.top} width={slot} height={height - PAD.top - PAD.bottom} />
                <path className="bar-up" d={bar(cx - bw / 2, y(0) - 1, y(r.up), bw)} />
                <path className="bar-down" d={bar(cx - bw / 2, y(0) + 1, y(-r.down), bw)} />
                <text className="tick" x={cx} y={height - PAD.bottom + 18} textAnchor="middle">{NAMES[r.species]}</text>
              </g>
            )
          })}
          {['3 days', '10 days'].map((t, i) => (
            <text key={t} className="axis-title" x={PAD.left + slot * (2 * i + 1)} y={height - PAD.bottom + 40} textAnchor="middle">{t} after inoculation</text>
          ))}
          <line className="grid" x1={PAD.left + slot * 2} x2={PAD.left + slot * 2} y1={PAD.top} y2={height - PAD.bottom + 44} />
        </svg>
        {hover !== null && (
          <div className="tooltip tooltip--top" role="status">
            <strong>{NAMES[order[hover].species]} chestnut, {order[hover].timepoint.replace('dpi', ' days')}</strong>
            <span>Up: {order[hover].up.toLocaleString()} genes</span>
            <span>Down: {order[hover].down.toLocaleString()} genes</span>
          </div>
        )}
      </div>
    </figure>
  )
}
