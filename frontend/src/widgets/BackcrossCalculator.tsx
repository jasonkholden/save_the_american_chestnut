import { useMemo, useState } from 'react'
import { useWidth } from '../useWidth'
import {
  americanFraction, GENERATIONS, MAP_CM, quantile, simulate, type Tree,
} from './backcrossModel'

const N = 400
const pct = (x: number, d = 1) => `${(x * 100).toFixed(d)}%`

function Histogram({ values, expected, width }: { values: number[]; expected: number; width: number }) {
  const lo = 0.4
  const binW = 0.01
  const nb = Math.round((1 - lo) / binW)
  const bins = new Array(nb).fill(0)
  for (const v of values) bins[Math.min(nb - 1, Math.max(0, Math.floor((v - lo) / binW)))]++
  const max = Math.max(...bins)
  const pad = { l: 20, r: 22, t: 8, b: 30 }
  const h = 150
  const bw = (width - pad.l - pad.r) / nb
  const x = (v: number) => pad.l + ((v - lo) / (1 - lo)) * (width - pad.l - pad.r)
  const y = (c: number) => pad.t + (1 - c / max) * (h - pad.t - pad.b)
  return (
    <svg viewBox={`0 0 ${width} ${h}`} width={width} height={h} role="img"
      aria-label={`Histogram of percent American genome across ${values.length} simulated trees`}>
      {bins.map((c, i) => c > 0 && (
        <path key={i} className="bar" d={roundedTop(pad.l + i * bw + 1, y(c), Math.max(1, bw - 2), h - pad.b - y(c))} />
      ))}
      <line className="axis" x1={pad.l} x2={width - pad.r} y1={h - pad.b} y2={h - pad.b} />
      {[0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1].map((t) => (
        <text key={t} className="tick" x={x(t)} y={h - pad.b + 16} textAnchor="middle">{Math.round(t * 100)}%</text>
      ))}
      <line className="expected" x1={x(expected)} x2={x(expected)} y1={pad.t - 4} y2={h - pad.b} />
    </svg>
  )
}

function roundedTop(x: number, y: number, w: number, h: number) {
  const r = Math.min(2, w / 2, h)
  return `M${x} ${y + h}V${y + r}Q${x} ${y} ${x + r} ${y}H${x + w - r}Q${x + w} ${y} ${x + w} ${y + r}V${y + h}Z`
}

function Painting({ tree, width }: { tree: Tree; width: number }) {
  const label = 34
  const rowH = 16
  const maxCm = Math.max(...MAP_CM)
  const sx = (cm: number) => (cm / maxCm) * (width - label - 4)
  return (
    <svg viewBox={`0 0 ${width} ${tree.length * rowH * 2 + 4}`} width={width} height={tree.length * rowH * 2 + 4}
      role="img" aria-label="Chromosomes of one simulated tree, colored by American or Chinese origin">
      {tree.map((pair, c) => (
        <g key={c} transform={`translate(0 ${c * rowH * 2 + 4})`}>
          <text className="tick" x={label - 8} y={rowH} textAnchor="end">{c + 1}</text>
          {pair.map((h, k) => h.map((s, j) => (
            <rect key={`${k}-${j}`} className={s.origin === 'A' ? 'seg seg--a' : 'seg seg--c'}
              x={label + sx(s.start)} y={k * (rowH - 2) + 2} width={Math.max(0.5, sx(s.end) - sx(s.start))}
              height={rowH - 6} rx={k === 0 && j === 0 ? 2 : 0} />
          )))}
        </g>
      ))}
    </svg>
  )
}

export default function BackcrossCalculator() {
  const [seed, setSeed] = useState(1904)
  const [gen, setGen] = useState(3)
  const [example, setExample] = useState(0)
  const [frameRef, width] = useWidth<HTMLDivElement>(640)
  const gens = useMemo(() => simulate(N, seed), [seed])
  const g = GENERATIONS[gen]
  const values = useMemo(() => gens[gen].map(americanFraction), [gens, gen])
  const sorted = useMemo(() => [...values].sort((a, b) => a - b), [values])
  const tree = gens[gen][example % N]

  return (
    <section className="widget" aria-labelledby="bc-title">
      <h3 id="bc-title">Try it: breed a backcross population</h3>
      <div className="seg-control" role="radiogroup" aria-label="Generation">
        {GENERATIONS.map((x, i) => (
          <button key={x.key} role="radio" aria-checked={i === gen} className={i === gen ? 'on' : undefined}
            onClick={() => { setGen(i); setExample(0) }}>
            {x.name}
          </button>
        ))}
      </div>
      <p className="widget__how">
        <strong>{g.name}</strong> = {g.how}. Simulated with {N} trees, using real chestnut chromosome
        lengths and random crossovers.
      </p>
      <dl className="widget__stats">
        <div><dt>Expected American genome</dt><dd>{pct(g.expected, 2)}</dd></div>
        <div><dt>Simulated median</dt><dd>{pct(quantile(sorted, 0.5))}</dd></div>
        <div><dt>Middle 90% of trees</dt><dd>{pct(quantile(sorted, 0.05), 0)}–{pct(quantile(sorted, 0.95), 0)}</dd></div>
      </dl>
      <div ref={frameRef} className="widget__plot">
        <p className="widget__label">How much of each tree's genome is American (the dark line is the expected value)</p>
        <Histogram values={values} expected={g.expected} width={width} />
        <div className="widget__row">
          <p className="widget__label">
            One tree's 12 chromosome pairs: {pct(values[example % N])} American
          </p>
          <button className="link-button" onClick={() => setExample((e) => e + 1)}>Show another tree</button>
        </div>
        <ul className="legend" aria-label="Legend">
          <li><span className="swatch seg--a" />American DNA</li>
          <li><span className="swatch seg--c" />Chinese DNA</li>
        </ul>
        <Painting tree={tree} width={width} />
      </div>
      <button className="button" onClick={() => { setSeed((s) => s + 1); setExample(0) }}>Run the breeding again</button>
    </section>
  )
}
