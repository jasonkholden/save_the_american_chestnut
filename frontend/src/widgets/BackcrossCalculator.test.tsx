import { fireEvent, render, screen } from '@testing-library/react'
import { expect, it } from 'vitest'
import BackcrossCalculator from './BackcrossCalculator'
import { splitWidgets } from '.'

it('switches generations and updates the expected value', () => {
  render(<BackcrossCalculator />)
  expect(screen.getByRole('radio', { name: 'BC3' })).toHaveAttribute('aria-checked', 'true')
  expect(screen.getByText('93.75%')).toBeInTheDocument()
  fireEvent.click(screen.getByRole('radio', { name: 'BC1' }))
  expect(screen.getByText('75.00%')).toBeInTheDocument()
  expect(screen.getByText(/= F1 × American\./)).toBeInTheDocument()
})

it('splits markdown around widget lines only', () => {
  expect(splitWidgets('a\n{{widget:backcross}}\nb')).toEqual(['a\n', 'backcross', '\nb'])
  expect(splitWidgets('inline {{widget:backcross}} text')).toEqual(['inline {{widget:backcross}} text'])
})
