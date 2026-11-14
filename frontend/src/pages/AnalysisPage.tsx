import Markdown from 'react-markdown'
import { Link, useParams } from 'react-router-dom'
import { api, type Analysis } from '../api'
import ChromosomeDotPlot, { type ChromRow, type PlotSeries } from '../components/ChromosomeDotPlot'
import DataTable, { type Column } from '../components/DataTable'
import StripPlot, { type StripGroup } from '../components/StripPlot'
import RunItYourself from '../components/RunItYourself'
import ResponseBars, { type ResponseRow } from '../components/ResponseBars'
import TradeoffPlot, { type Band, type TradeoffPoint } from '../components/TradeoffPlot'
import { ErrorMessage, Loading } from '../components/Status'
import { useFetch } from '../useFetch'

type Row = Record<string, string | number | null>
const num = (digits: number) => (v: unknown) => Number(v).toLocaleString(undefined, {
  minimumFractionDigits: digits, maximumFractionDigits: digits,
})

const ASSEMBLY_COLUMNS: Column<Row>[] = [
  { key: 'label', label: 'Assembly' },
  { key: 'common_name', label: 'Species' },
  { key: 'level', label: 'Level' },
  { key: 'size_mb', label: 'Size (Mb)', numeric: true, format: num(0) },
  { key: 'chromosomes', label: 'Chromosomes', numeric: true, format: num(0) },
  { key: 'contigs', label: 'Contigs', numeric: true, format: num(0) },
  { key: 'contig_n50_mb', label: 'Contig N50 (Mb)', numeric: true, format: num(2) },
  { key: 'gc_percent', label: 'GC %', numeric: true, format: num(1) },
  { key: 'protein_coding_genes', label: 'Protein-coding genes', numeric: true, format: num(0) },
  { key: 'release_date', label: 'Released', nowrap: true },
]

const CHROM_SERIES: PlotSeries[] = [
  { label: 'Ellis-1', name: 'American (Ellis-1)', shape: 'circle' },
  { label: 'Mahogany hap1', name: 'Chinese (Mahogany)', shape: 'square' },
  { label: 'Marrone di Chiusa Pesio', name: 'European (Marrone)', shape: 'diamond' },
]

function GenomeAssemblies({ a }: { a: Analysis }) {
  const chroms = a.tables.chromosomes as unknown as ChromRow[]
  const wide = (a.tables.chromosome_length_ratio ?? []) as Row[]
  return (
    <>
      <h2>Chromosome lengths line up across species</h2>
      <p>
        Each row is one chromosome. If the three species' chromosomes correspond, their markers
        sit close together. Hover a row for exact lengths.
      </p>
      <ChromosomeDotPlot rows={chroms} series={CHROM_SERIES} />
      <details className="table-view">
        <summary>Show chromosome lengths relative to the American reference</summary>
        <DataTable
          rows={wide}
          columns={Object.keys(wide[0] ?? {}).map((k) => ({
            key: k, label: k === 'chromosome' ? 'Chromosome' : k, numeric: true,
            format: k === 'chromosome' ? num(0) : num(3),
          }))}
        />
      </details>
      <h2>All public assemblies</h2>
      <DataTable rows={a.tables.assemblies} columns={ASSEMBLY_COLUMNS} />
    </>
  )
}

const REGION_GROUPS: StripGroup[] = [
  { key: 'North', name: 'North', shape: 'circle' },
  { key: 'Central', name: 'Central', shape: 'circle' },
  { key: 'South', name: 'South', shape: 'circle' },
]

const STATE_NAMES: Record<string, string> = {
  AL: 'Alabama', CT: 'Connecticut', DE: 'Delaware', GA: 'Georgia', IN: 'Indiana', KY: 'Kentucky',
  MA: 'Massachusetts', MD: 'Maryland', ME: 'Maine', MI: 'Michigan', MS: 'Mississippi',
  NC: 'North Carolina', NH: 'New Hampshire', NJ: 'New Jersey', NY: 'New York', OH: 'Ohio',
  PA: 'Pennsylvania', RI: 'Rhode Island', SC: 'South Carolina', TN: 'Tennessee', VA: 'Virginia',
  VT: 'Vermont', WV: 'West Virginia',
}

function ClimateSnps({ a }: { a: Analysis }) {
  const trees = a.tables.trees as { state: string | null; region: string | null; pc1: number }[]
  const states = [...(a.tables.states as { state: string; lat: number }[])].sort((x, y) => y.lat - x.lat)
  const points = trees
    .filter((t) => t.state && t.region)
    .map((t) => ({ row: t.state!, x: t.pc1, group: t.region! }))
  return (
    <>
      <h2>Trees from the north are genetically similar; southern trees vary widely</h2>
      <p>
        Each dot is one wild tree, placed by its score on the first principal component (PC1) of
        the climate-associated SNPs. Higher scores are more typical of northern trees. States are
        ordered from north (top) to south. The vertical bar marks each state's median.
      </p>
      <StripPlot
        points={points}
        rows={states.map((s) => ({ key: s.state, label: s.state }))}
        groups={REGION_GROUPS}
        xLabel="PC1 score (higher = more northern profile)"
        rowLabel={(st, n, med) => `${STATE_NAMES[st] ?? st}: ${n} ${n === 1 ? 'tree' : 'trees'}, median PC1 ${med.toFixed(0)}`}
      />
      <details className="table-view">
        <summary>Show the per-state summary</summary>
        <DataTable rows={states as unknown as Row[]} columns={[
          { key: 'state', label: 'State' },
          { key: 'region', label: 'Region' },
          { key: 'trees', label: 'Trees', numeric: true, format: num(0) },
          { key: 'lat', label: 'Approx. latitude', numeric: true, format: num(1) },
          { key: 'pc1_median', label: 'Median PC1', numeric: true, format: num(1) },
        ]} />
      </details>
      <h2>By region</h2>
      <DataTable rows={a.tables.regions} columns={[
        { key: 'region', label: 'Region' },
        { key: 'trees', label: 'Trees', numeric: true, format: num(0) },
        { key: 'pc1_median', label: 'Median PC1', numeric: true, format: num(1) },
        { key: 'pc1_sd', label: 'PC1 spread (SD)', numeric: true, format: num(1) },
        { key: 'het_mean', label: 'Mean heterozygosity', numeric: true, format: num(3) },
      ]} />
    </>
  )
}

function ResistanceTradeoff({ a }: { a: Analysis }) {
  const bands = a.tables.bands as unknown as Band[]
  const points = a.tables.points as unknown as TradeoffPoint[]
  return (
    <>
      <h2>Resistance falls as American ancestry rises, but not for every tree</h2>
      <p>
        Each dot is one hybrid tree. Resistance is the tree's genomic breeding value: 0 is the
        average American chestnut and 100 the average Chinese chestnut. The lines follow the
        median tree and the top 10% in each ancestry band. Hover a band for its numbers.
      </p>
      <TradeoffPlot points={points} bands={bands} />
      <h2>By ancestry band</h2>
      <DataTable rows={bands as unknown as Row[]} columns={[
        { key: 'band', label: 'American ancestry', nowrap: true },
        { key: 'trees', label: 'Trees', numeric: true, format: num(0) },
        { key: 'median', label: 'Median', numeric: true, format: num(0) },
        { key: 'p90', label: 'Top 10% at least', numeric: true, format: num(0) },
        { key: 'max', label: 'Best', numeric: true, format: num(0) },
        { key: 'share_halfway', label: 'Share scoring 50+', numeric: true, format: (v) => `${(Number(v) * 100).toFixed(1)}%` },
      ]} />
      <h2>By breeding generation</h2>
      <DataTable rows={a.tables.generations} columns={[
        { key: 'generation', label: 'Generation', nowrap: true },
        { key: 'trees', label: 'Trees', numeric: true, format: num(0) },
        { key: 'american', label: 'Median American ancestry', numeric: true, format: (v) => (v === null ? '—' : `${(Number(v) * 100).toFixed(0)}%`) },
        { key: 'median', label: 'Median resistance', numeric: true, format: num(0) },
        { key: 'p90', label: 'Top 10% at least', numeric: true, format: num(0) },
      ]} />
    </>
  )
}

const SPECIES_NAME: Record<string, string> = { mollissima: 'Chinese', dentata: 'American' }
const speciesFmt = (v: unknown) => SPECIES_NAME[String(v)] ?? String(v)
const dayFmt = (v: unknown) => String(v).replace('dpi', ' days')

function BlightResponse({ a }: { a: Analysis }) {
  return (
    <>
      <h2>American chestnut reacts to the fungus with more genes</h2>
      <p>
        Number of genes whose expression changes at least twofold in inoculated stems compared
        with wounded-only stems. Hover a pair of bars for the counts.
      </p>
      <ResponseBars rows={a.tables.summary as unknown as ResponseRow[]} />
      <DataTable rows={a.tables.summary} columns={[
        { key: 'species', label: 'Species', format: speciesFmt },
        { key: 'timepoint', label: 'Time', format: dayFmt, nowrap: true },
        { key: 'inoculated', label: 'Inoculated samples', numeric: true },
        { key: 'wounded', label: 'Wounded samples', numeric: true },
        { key: 'genotypes', label: 'Trees', numeric: true },
        { key: 'genes_tested', label: 'Genes tested', numeric: true, format: num(0) },
        { key: 'up', label: 'Up', numeric: true, format: num(0) },
        { key: 'down', label: 'Down', numeric: true, format: num(0) },
      ]} />
      <h2>Checking our work against the authors'</h2>
      <p>
        We re-ran the analysis from the published counts and compared every gene with the
        authors' own results. Correlation is between fold changes; the Jaccard index is the share
        of responsive genes found by both analyses.
      </p>
      <DataTable rows={a.tables.authors_check} columns={[
        { key: 'species', label: 'Species', format: speciesFmt },
        { key: 'timepoint', label: 'Time', format: dayFmt, nowrap: true },
        { key: 'genes_compared', label: 'Genes compared', numeric: true, format: num(0) },
        { key: 'lfc_pearson', label: 'Fold-change correlation', numeric: true, format: num(3) },
        { key: 'degs_ours', label: 'Responsive (ours)', numeric: true, format: num(0) },
        { key: 'degs_authors', label: 'Responsive (authors)', numeric: true, format: num(0) },
        { key: 'jaccard', label: 'Jaccard', numeric: true, format: num(2) },
      ]} />
      <h2>Most strongly induced genes</h2>
      <p>
        Gene names are identifiers from the Ellis-1 and Mahogany genome annotations; public
        functional descriptions for these genes are not yet linked here.
      </p>
      <DataTable rows={a.tables.top_up} columns={[
        { key: 'species', label: 'Species', format: speciesFmt },
        { key: 'timepoint', label: 'Time', format: dayFmt, nowrap: true },
        { key: 'gene', label: 'Gene', nowrap: true },
        { key: 'log2fc', label: 'log₂ fold change', numeric: true, format: num(2) },
        { key: 'base_mean', label: 'Mean count', numeric: true, format: num(0) },
      ]} />
    </>
  )
}

function GenomicPrediction({ a }: { a: Analysis }) {
  return (
    <>
      <h2>Model summary</h2>
      <DataTable rows={a.tables.stats} columns={[
        { key: 'trees_genotyped', label: 'Trees genotyped', numeric: true, format: num(0) },
        { key: 'snps_used', label: 'SNPs used', numeric: true, format: num(0) },
        { key: 'trees_phenotyped', label: 'Trees with phenotype', numeric: true, format: num(0) },
        { key: 'families', label: 'Maternal families', numeric: true, format: num(0) },
        { key: 'h2', label: 'Heritability', numeric: true, format: num(2) },
        { key: 'r_with_authors', label: 'r with published', numeric: true, format: num(2) },
      ]} />
      <h2>Cross-validation</h2>
      <p>
        Each fold leaves out a fifth of the trees, fits the model to the rest, and predicts the
        left-out trees. Holding out whole families is the harder, more realistic test.
      </p>
      <DataTable rows={a.tables.cv} columns={[
        { key: 'scheme', label: 'Held out', nowrap: true },
        { key: 'fold', label: 'Fold', numeric: true },
        { key: 'n_test', label: 'Test trees', numeric: true, format: num(0) },
        { key: 'h2_train', label: 'Heritability (training)', numeric: true, format: num(2) },
        { key: 'predictive_ability', label: 'Predictive ability (r)', numeric: true, format: num(2) },
        { key: 'accuracy', label: 'Accuracy', numeric: true, format: num(2) },
      ]} />
    </>
  )
}

const VIEWS: Record<string, (props: { a: Analysis }) => React.ReactNode> = {
  'genomic-prediction': GenomicPrediction,
  'blight-response': BlightResponse,
  'resistance-tradeoff': ResistanceTradeoff,
  'genome-assemblies': GenomeAssemblies,
  'climate-snps': ClimateSnps,
}

export default function AnalysisPage() {
  const { id = '' } = useParams()
  const state = useFetch(() => api.analysis(id), id)
  if (state.status === 'loading') return <Loading />
  if (state.status === 'error') return <ErrorMessage error={state.error} />
  const a = state.data
  const View = VIEWS[a.id]
  return (
    <article className="analysis">
      <p className="crumb"><Link to="/research">Back to research</Link></p>
      <h1>{a.title}</h1>
      <p className="lede">{a.question}</p>
      <section aria-labelledby="findings">
        <h2 id="findings">What we found</h2>
        <ul className="findings">{a.findings.map((f, i) => <li key={i}>{f}</li>)}</ul>
      </section>
      {View && <View a={a} />}
      <section className="method" aria-labelledby="method">
        <h2 id="method">Method</h2>
        <Markdown>{a.method}</Markdown>
        <p className="meta">Generated {a.generated}.</p>
      </section>
      {a.reproduce && <RunItYourself r={a.reproduce} />}
      <section className="refs" aria-labelledby="sources">
        <h2 id="sources">Data sources</h2>
        <ul>{a.sources.map((s) => <li key={s.url}><a href={s.url}>{s.name}</a></li>)}</ul>
      </section>
    </article>
  )
}
