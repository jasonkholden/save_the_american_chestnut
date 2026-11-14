import type { ComponentType } from 'react'
import BackcrossCalculator from './BackcrossCalculator'

/** Widgets that content can embed with a line containing only {{widget:name}}. */
export const WIDGETS: Record<string, ComponentType> = {
  backcross: BackcrossCalculator,
}

const WIDGET_LINE = /^\{\{widget:([a-z0-9-]+)\}\}$/m

/** Split Markdown into alternating [markdown, widgetName, markdown, ...] chunks. */
export function splitWidgets(body: string): string[] {
  return body.split(new RegExp(WIDGET_LINE.source, 'gm'))
}
