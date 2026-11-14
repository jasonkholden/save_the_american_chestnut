import { render, screen } from '@testing-library/react'
import { createMemoryRouter, RouterProvider } from 'react-router-dom'
import { afterEach, expect, it, vi } from 'vitest'
import ArticlePage from './ArticlePage'

afterEach(() => vi.restoreAllMocks())

function renderAt(path: string) {
  const router = createMemoryRouter([{ path: '/learn/:track/:slug', element: <ArticlePage /> }], {
    initialEntries: [path],
  })
  render(<RouterProvider router={router} />)
}

it('renders markdown, sources and pager', async () => {
  vi.spyOn(globalThis, 'fetch').mockResolvedValue(
    new Response(JSON.stringify({
      track: 'intro', slug: 'b', title: 'Page B', summary: 'S', order: 2,
      body: 'Some **bold** text.[@1]', references: [{ text: 'Ref', url: 'https://x.org' }],
      prev: { track: 'intro', slug: 'a', title: 'Page A', summary: '', order: 1 }, next: null,
    })),
  )
  renderAt('/learn/intro/b')
  expect(await screen.findByRole('heading', { level: 1, name: 'Page B' })).toBeInTheDocument()
  expect(screen.getByText('bold').tagName).toBe('STRONG')
  expect(screen.getByRole('link', { name: 'Ref' })).toHaveAttribute('href', 'https://x.org')
  expect(screen.getByRole('link', { name: '[1]' })).toHaveAttribute('href', '#ref-1')
  expect(document.getElementById('ref-1')).toHaveTextContent('Ref')
  expect(screen.getByRole('link', { name: 'Previous: Page A' })).toHaveAttribute('href', '/learn/intro/a')
})

it('shows a not-found message on 404', async () => {
  vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response('{}', { status: 404 }))
  renderAt('/learn/intro/missing')
  expect(await screen.findByText("There's no page at this address")).toBeInTheDocument()
})
