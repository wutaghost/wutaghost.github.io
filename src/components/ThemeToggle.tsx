import { useTheme } from '../lib/theme'
import { useI18n } from '../lib/i18n'

export function ThemeToggle() {
  const { theme, toggle } = useTheme()
  const { pick } = useI18n()
  const label = pick(theme === 'dark' ? { zh: '切换到浅色模式', en: 'Switch to light mode' } : { zh: '切换到暗色模式', en: 'Switch to dark mode' })
  return (
    <button className="theme-toggle" type="button" onClick={toggle} aria-label={label} title={label}>
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        {theme === 'dark' ? <><circle cx="12" cy="12" r="4" /><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5" /></> : <path d="M20.5 14A8.7 8.7 0 0 1 10 3.5 8.7 8.7 0 1 0 20.5 14Z" />}
      </svg>
    </button>
  )
}
