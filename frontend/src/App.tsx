import { lazy, Suspense, type ReactNode } from 'react'
import { createBrowserRouter, RouterProvider } from 'react-router-dom'
import { NotFoundError } from './api'
import Layout from './components/Layout'
import { ErrorMessage, Loading } from './components/Status'
import Home from './pages/Home'

// Pages beyond the home page load on demand to keep the first download small.
const TrackPage = lazy(() => import('./pages/TrackPage'))
const ArticlePage = lazy(() => import('./pages/ArticlePage'))
const ResearchPage = lazy(() => import('./pages/ResearchPage'))
const AnalysisPage = lazy(() => import('./pages/AnalysisPage'))
const CodePage = lazy(() => import('./pages/CodePage'))

const page = (el: ReactNode) => <Suspense fallback={<Loading />}>{el}</Suspense>

const router = createBrowserRouter([
  {
    element: <Layout />,
    children: [
      { path: '/', element: <Home /> },
      { path: '/learn/:track', element: page(<TrackPage />) },
      { path: '/learn/:track/:slug', element: page(<ArticlePage />) },
      { path: '/research', element: page(<ResearchPage />) },
      { path: '/research/:id', element: page(<AnalysisPage />) },
      { path: '/code/*', element: page(<CodePage />) },
      { path: '*', element: <ErrorMessage error={new NotFoundError()} /> },
    ],
  },
])

export default function App() {
  return <RouterProvider router={router} />
}
