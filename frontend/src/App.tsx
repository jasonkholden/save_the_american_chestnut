import { createBrowserRouter, RouterProvider } from 'react-router-dom'
import Layout from './components/Layout'
import ArticlePage from './pages/ArticlePage'
import Home from './pages/Home'
import ResearchPage from './pages/ResearchPage'
import TrackPage from './pages/TrackPage'
import { NotFoundError } from './api'
import { ErrorMessage } from './components/Status'

const router = createBrowserRouter([
  {
    element: <Layout />,
    children: [
      { path: '/', element: <Home /> },
      { path: '/learn/:track', element: <TrackPage /> },
      { path: '/learn/:track/:slug', element: <ArticlePage /> },
      { path: '/research', element: <ResearchPage /> },
      { path: '*', element: <ErrorMessage error={new NotFoundError()} /> },
    ],
  },
])

export default function App() {
  return <RouterProvider router={router} />
}
