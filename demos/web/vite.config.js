import { cpSync, createReadStream } from 'node:fs'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'
import { fileURLToPath } from 'node:url'
import tailwindcss from '@tailwindcss/vite'

const path = (part) => fileURLToPath(new URL(part, import.meta.url))
export default defineConfig({
  base: './',
  plugins: [
    react(),
    tailwindcss(),
    {
      name: 'offline-catalog',
      configureServer(server) {
        server.middlewares.use('/components', (req, res, next) => {
          if (!/^\/(modules\/)?[a-z0-9-]+\.(css|js)(\?.*)?$/i.test(req.url)) return next()
          const file = path('../../dist/components' + req.url.split('?')[0])
          res.setHeader(
            'Content-Type',
            file.endsWith('.js') ? 'text/javascript; charset=utf-8' : 'text/css',
          )
          createReadStream(file).on('error', next).pipe(res)
        })
      },
      writeBundle(options) {
        if (!options.dir?.endsWith('showroom')) return
        cpSync(path('../../dist/components'), path('../../dist/showroom/components'), {
          recursive: true,
        })
      },
    },
  ],
  resolve: {
    alias: { cn: path('./src/cn.js'), '@upstream': path('../../components/upstream') },
    dedupe: ['react', 'react-dom', 'radix-ui'],
  },
  server: { fs: { allow: [path('.'), path('../../components/upstream')] } },
  build: {
    rolldownOptions: {
      output: {
        codeSplitting: {
          groups: [{ name: 'motion', test: /node_modules[\\/](motion|framer-motion)/ }],
        },
      },
    },
    outDir: '../../dist/showroom',
    emptyOutDir: true,
  },
})
