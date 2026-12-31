import { useCallback, useEffect, useRef, useState } from 'react'
import { useValley } from '../store'
import './SecretLetter.css'

const PARAGRAPHS = [
  "I wish you could see yourself through my eyes for even a little while. Maybe then you would understand why I find so much beauty in you. It's your smile, those adorable little reactions, the way you talk to me when you're excited, and even the tiniest things you probably don't notice about yourself. I don't think I fell for just one thing about you. I fell for all the little pieces that make you who you are. You are so genuinely pretty, inside and out. ❤️",
  "I don't want my love to exist only in the things I tell you. I want you to feel it in the way I show up for you. I want to be someone you can come running to when everything feels overwhelming. Someone you don't have to pretend to be happy around. Someone who will listen when you need to talk and hold you close when words aren't enough. And when something makes you happy, I want to celebrate it with you, because your happiness genuinely becomes mine too.",
  "And Bhavya, about your mum, I understand why she might have doubts about me. She is your mother, and naturally, she wants to protect her little girl. I respect that. I don't expect her to trust me just because I say the right things. I hope that someday, through my actions and the way I treat you, I can make her feel comfortable about me too. ❤️",
  "Your dad's love for you is something I could never compare myself to. It's a special kind of love, and I would never want to replace it. I just want to become another person in your life who makes you feel loved, valued, protected, and understood. I want to keep choosing you in the smallest everyday moments, not just on beautiful days.",
  "I may not always know the perfect words, but I hope you never have to question whether you have someone standing beside you.",
  "And after your mum and dad, I hope I can be the third person who loves you the most in this entire world.",
]

const PETALS = [
  { left: '8%', dur: '10.5s', delay: '0s', sway: '70px', rot: '250deg', scale: 0.9 },
  { left: '22%', dur: '12s', delay: '1.8s', sway: '105px', rot: '310deg', scale: 0.72 },
  { left: '38%', dur: '9.8s', delay: '3.2s', sway: '65px', rot: '220deg', scale: 1.05 },
  { left: '54%', dur: '11.4s', delay: '0.7s', sway: '95px', rot: '295deg', scale: 0.8 },
  { left: '70%', dur: '10.2s', delay: '2.5s', sway: '80px', rot: '260deg', scale: 0.95 },
  { left: '84%', dur: '12.6s', delay: '1.2s', sway: '55px', rot: '340deg', scale: 0.78 },
  { left: '92%', dur: '11s', delay: '4.1s', sway: '88px', rot: '240deg', scale: 0.85 },
  { left: '14%', dur: '13s', delay: '5.1s', sway: '78px', rot: '275deg', scale: 0.68 },
  { left: '62%', dur: '10.8s', delay: '4.6s', sway: '62px', rot: '320deg', scale: 0.88 },
]

function BotanicalCorner({ className }) {
  return (
    <svg className={`letter-corner ${className}`} viewBox="0 0 100 100" fill="none" aria-hidden="true">
      <path d="M8 82 C14 48, 36 24, 78 12" stroke="#244735" strokeWidth="1.2" strokeLinecap="round" opacity="0.58" />
      <path d="M24 54 C14 44, 16 32, 26 26 C30 36, 29 46, 24 54 Z" fill="#5D7B63" opacity="0.34" />
      <path d="M44 34 C40 20, 48 12, 58 14 C56 24, 51 31, 44 34 Z" fill="#5D7B63" opacity="0.32" />
      <path d="M36 42 C46 46, 54 44, 62 38 C52 34, 43 36, 36 42 Z" fill="#5D7B63" opacity="0.28" />
      <circle cx="24" cy="24" r="5" fill="#A83243" opacity="0.48" />
      <circle cx="20" cy="21" r="2.7" fill="#C96470" opacity="0.58" />
      <circle cx="24" cy="24" r="1.7" fill="#C7A56B" opacity="0.88" />
      <circle cx="60" cy="18" r="3.3" fill="#A83243" opacity="0.44" />
      <circle cx="60" cy="18" r="1.3" fill="#C7A56B" opacity="0.82" />
      <circle cx="14" cy="48" r="2.2" fill="#C7A56B" opacity="0.52" />
    </svg>
  )
}

export default function SecretLetter() {
  const { letterOpen, set } = useValley()
  const [visible, setVisible] = useState(false)
  const triggerRef = useRef(null)
  const closeRef = useRef(null)
  const paperRef = useRef(null)

  useEffect(() => {
    const timer = window.setTimeout(() => setVisible(true), 600)
    return () => window.clearTimeout(timer)
  }, [])

  const openLetter = useCallback(() => {
    set({ letterOpen: true, focus: null })
  }, [set])

  const closeLetter = useCallback(() => {
    set({ letterOpen: false })
    window.setTimeout(() => triggerRef.current?.focus(), 60)
  }, [set])

  useEffect(() => {
    if (!letterOpen) return
    if (paperRef.current) paperRef.current.scrollTop = 0
    const focusTimer = window.setTimeout(() => closeRef.current?.focus(), 180)
    const onKey = (e) => {
      if (e.key === 'Escape') {
        e.preventDefault()
        closeLetter()
      }
    }
    window.addEventListener('keydown', onKey)
    return () => {
      window.clearTimeout(focusTimer)
      window.removeEventListener('keydown', onKey)
    }
  }, [letterOpen, closeLetter])

  return (
    <>
      <div className={`sky-secret ${visible ? 'visible' : ''} ${letterOpen ? 'hidden-for-letter' : ''}`}>
        <button
          ref={triggerRef}
          type="button"
          className="sky-name-btn"
          onClick={openLetter}
          aria-label="Tap your name, Bhavya, to open your secret letter"
          aria-haspopup="dialog"
          aria-expanded={letterOpen}
        >
          <span className="sky-sparkles" aria-hidden="true">
            <i /><i /><i /><i /><i /><i /><i />
          </span>
          Bhavya
        </button>
        <button type="button" className="sky-hint" onClick={openLetter}>
          There&apos;s something I want you to read. Tap your name, Bhavya ♥
        </button>
      </div>

      <div
        className={`letter-backdrop ${letterOpen ? 'open' : ''}`}
        role="dialog"
        aria-modal="true"
        aria-labelledby="secret-letter-title"
        aria-hidden={!letterOpen}
        onClick={(e) => {
          if (e.target === e.currentTarget) closeLetter()
        }}
      >
        <div className="letter-petals" aria-hidden="true">
          {PETALS.map((p, idx) => (
            <span
              key={idx}
              style={{
                left: p.left,
                '--dur': p.dur,
                '--delay': p.delay,
                '--sway': p.sway,
                '--rot': p.rot,
                transform: `scale(${p.scale})`,
              }}
            />
          ))}
        </div>

        <article ref={paperRef} className="letter-paper">
          <BotanicalCorner className="tl" />
          <BotanicalCorner className="tr" />

          <div className="letter-ornament" aria-hidden="true">
            <i />
            <span>❦</span>
            <i />
          </div>

          <h2 id="secret-letter-title" className="letter-salutation">
            My Bhavuu,
          </h2>

          <div className="letter-body">
            {PARAGRAPHS.map((text, idx) => (
              <p
                key={idx}
                className="letter-line"
                style={{ '--d': `${0.25 + idx * 0.28}s` }}
              >
                {text}
              </p>
            ))}
          </div>

          <p className="letter-signature" style={{ '--d': `${0.25 + PARAGRAPHS.length * 0.28 + 0.12}s` }}>
            Just me, your Rahul. Always your biggest supporter. ❤️
          </p>

          <div className="letter-ornament bottom" aria-hidden="true">
            <i />
            <span>❀</span>
            <i />
          </div>

          <div className="letter-actions" style={{ '--d': `${0.25 + PARAGRAPHS.length * 0.28 + 0.28}s` }}>
            <button
              ref={closeRef}
              type="button"
              className="letter-close-btn"
              onClick={closeLetter}
            >
              Back to our garden ♥
            </button>
          </div>
        </article>
      </div>
    </>
  )
}
