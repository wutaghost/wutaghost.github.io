import { defineConfig, type Plugin } from 'vite'
import react from '@vitejs/plugin-react'

function woff2OnlyFontsource(): Plugin {
  return {
    name: 'woff2-only-fontsource',
    enforce: 'pre',
    transform(code, id) {
      if (!id.includes('@fontsource/') || !id.endsWith('.css')) return null
      let next = code.replace(/,\s*url\([^)]+\.woff\)\s*format\(['"]woff['"]\)/g, '')
      if (id.includes('@fontsource/noto-serif-sc/')) {
        next = next.replace(/\/\*\s*noto-serif-sc-(?:cyrillic|vietnamese|latin-ext)-[^*]+\*\/\s*@font-face\s*\{[^}]*\}\s*/g, '')
      }
      return { code: next, map: null }
    },
  }
}

export default defineConfig({
  plugins: [woff2OnlyFontsource(), react()],
  base: '/',
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('node_modules/three/')) return 'three'
          if (id.includes('node_modules/gsap/') || id.includes('node_modules/lenis/')) return 'motion'
        },
      },
    },
  },
})
