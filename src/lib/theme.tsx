import { createContext, useContext, useEffect, useLayoutEffect, useState, type ReactNode } from 'react'

type Theme = 'light' | 'dark'
const KEY = 'wutaghost-theme'
const ThemeContext = createContext<{ theme: Theme; toggle: () => void }>(null!)

function savedTheme(): Theme | null {
  try {
    const value = localStorage.getItem(KEY)
    return value === 'light' || value === 'dark' ? value : null
  } catch { return null }
}

export function ThemeProvider({ children }: { children: ReactNode }) {
  const [preference, setPreference] = useState(savedTheme)
  const [systemDark, setSystemDark] = useState(() => matchMedia('(prefers-color-scheme: dark)').matches)
  const theme = preference ?? (systemDark ? 'dark' : 'light')

  useEffect(() => {
    const media = matchMedia('(prefers-color-scheme: dark)')
    const update = () => setSystemDark(media.matches)
    const sync = (event: StorageEvent) => { if (event.key === KEY || event.key === null) setPreference(savedTheme()) }
    media.addEventListener('change', update)
    window.addEventListener('storage', sync)
    return () => { media.removeEventListener('change', update); window.removeEventListener('storage', sync) }
  }, [])

  useLayoutEffect(() => {
    document.documentElement.dataset.theme = theme
    document.documentElement.style.colorScheme = theme
    document.querySelector('meta[name="theme-color"]')?.setAttribute('content', theme === 'dark' ? '#292b33' : '#f2efe7')
    // WebGL shares the palette but owns its drawing loop, including static mode.
    window.dispatchEvent(new Event('themechange'))
  }, [theme])

  const toggle = () => {
    const next = theme === 'dark' ? 'light' : 'dark'
    setPreference(next)
    try { localStorage.setItem(KEY, next) } catch { /* The current tab still works when storage is unavailable. */ }
  }

  return <ThemeContext.Provider value={{ theme, toggle }}>{children}</ThemeContext.Provider>
}

export const useTheme = () => useContext(ThemeContext)
