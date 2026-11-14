import react from '@vitejs/plugin-react'
import { defineConfig } from 'vitest/config'

export default defineConfig({
  plugins: [react()],
  server: { port: 3009, strictPort: true, proxy: { '/api': process.env.CHESTNUT_API ?? 'http://127.0.0.1:8009' } },
  test: { environment: 'jsdom', setupFiles: ['./src/test-setup.ts'] },
})
