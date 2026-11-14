import { Link, NavLink, Outlet } from 'react-router-dom'

const nav = [
  { to: '/learn/intro', label: 'The tree' },
  { to: '/learn/genetics-basic', label: 'Genetics basics' },
  { to: '/learn/genetics-advanced', label: 'Chestnut genomics' },
  { to: '/research', label: 'Research' },
]

export default function Layout() {
  return (
    <>
      <a className="skip" href="#main">Skip to content</a>
      <header className="site-header">
        <Link to="/" className="wordmark">American Chestnut</Link>
        <nav aria-label="Main">
          {nav.map((n) => (
            <NavLink key={n.to} to={n.to}>{n.label}</NavLink>
          ))}
        </nav>
      </header>
      <main id="main">
        <Outlet />
      </main>
      <footer className="site-footer">
        <p>
          An open project to explain and analyze the genetics of chestnut restoration.
          Every claim on this site is cited; if you spot an error, tell us.
        </p>
      </footer>
    </>
  )
}
