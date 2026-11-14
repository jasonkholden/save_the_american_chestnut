export interface Column<T> {
  key: keyof T & string
  label: string
  format?: (v: T[keyof T], row: T) => string
  numeric?: boolean
  nowrap?: boolean
}

export default function DataTable<T extends Record<string, unknown>>({
  rows, columns, caption,
}: { rows: T[]; columns: Column<T>[]; caption?: string }) {
  return (
    <div className="table-scroll">
      <table className="data">
        {caption && <caption>{caption}</caption>}
        <thead>
          <tr>{columns.map((c) => <th key={c.key} className={c.numeric ? 'num' : undefined} scope="col">{c.label}</th>)}</tr>
        </thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i}>
              {columns.map((c) => {
                const v = r[c.key]
                const text = v === null || v === undefined ? '—' : c.format ? c.format(v as T[keyof T], r) : String(v)
                return <td key={c.key} className={c.numeric ? 'num' : c.nowrap ? 'nowrap' : undefined}>{text}</td>
              })}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
