import { defineConfig } from '@playwright/test'
export default defineConfig({
  testDir: './tests',
  use: { baseURL: 'http://127.0.0.1:4174', channel: 'msedge' },
  webServer: {
    command: 'python -m http.server 4174 --bind 127.0.0.1 --directory ../../dist/showroom',
    url: 'http://127.0.0.1:4174',
  },
})
