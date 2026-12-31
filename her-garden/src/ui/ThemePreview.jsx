import { useCallback, useEffect, useState } from 'react'

const THEMES = [
  { id: 'emerald', label: 'Emerald Conservatory' },
  { id: 'ivory', label: 'Ivory and Crimson' },
  { id: 'white', label: 'White Garden' },
  { id: 'forest', label: 'Forest and Rose' },
]
const VALID = new Set(THEMES.map((t) => t.id))
const COOKIE_NAME = 'bhavya_theme'

function readSharedTheme() {
  try {
    const m = document.cookie.match(/(?:^|;\s*)bhavya_theme=([^;]+)/)
    if (m && VALID.has(decodeURIComponent(m[1]))) return decodeURIComponent(m[1])
  } catch (_) {}
  return null
}

function writeSharedTheme(theme) {
  try {
    document.cookie = `${COOKIE_NAME}=${encodeURIComponent(theme)}; path=/; max-age=31536000; SameSite=Lax`
  } catch (_) {}
}

function resolveTheme() {
  const params = new URLSearchParams(window.location.search)
  const fromUrl = params.get('theme')
  if (fromUrl && VALID.has(fromUrl)) return fromUrl
  const fromCookie = readSharedTheme()
  if (fromCookie) return fromCookie
  return 'emerald'
}

export default function ThemePreview() {
  const params = new URLSearchParams(window.location.search)
  const showControls = import.meta.env.DEV && params.has('preview')
  const [theme, setTheme] = useState(resolveTheme)

  const apply = useCallback((next, persist = true) => {
    const safe = VALID.has(next) ? next : 'emerald'
    document.documentElement.setAttribute('data-theme', safe)
    if (persist) writeSharedTheme(safe)
    setTheme(safe)
  }, [])

  useEffect(() => {
    const paramsNow = new URLSearchParams(window.location.search)
    const fromUrl = paramsNow.get('theme')
    if (fromUrl && VALID.has(fromUrl)) {
      apply(fromUrl, true)
    } else {
      document.documentElement.setAttribute('data-theme', theme)
    }
    const sync = () => {
      const latest = readSharedTheme()
      if (latest && latest !== document.documentElement.getAttribute('data-theme')) {
        apply(latest, false)
      }
    }
    window.addEventListener('focus', sync)
    document.addEventListener('visibilitychange', sync)
    return () => {
      window.removeEventListener('focus', sync)
      document.removeEventListener('visibilitychange', sync)
    }
  }, [apply, theme])

  if (!showControls) return null

  return (
    <div className="bv-dev-switcher" role="toolbar" aria-label="Developer theme preview">
      {THEMES.map((t) => (
        <button
          key={t.id}
          type="button"
          className={theme === t.id ? 'active' : ''}
          aria-pressed={theme === t.id}
          onClick={() => apply(t.id, true)}
        >
          {t.label}
        </button>
      ))}
    </div>
  )
}
