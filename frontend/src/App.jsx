import { useEffect, useRef, useState } from 'react'
import './App.css'

const EXAMPLES = [
  { id: 'sum', label: 'Do numbers ka sum', problem: 'Do numbers ka sum nikalo' },
  { id: 'max', label: 'List me sabse bada number', problem: 'List me sabse bada number dhoondo' },
  { id: 'factorial', label: 'Factorial nikalo', problem: 'Kisi number ka factorial nikalo' },
]

export default function App() {
  const [problem, setProblem] = useState('')
  const [transcript, setTranscript] = useState('')
  const [listening, setListening] = useState(false)
  const [speechLang, setSpeechLang] = useState('hi-IN')
  const [speechSupported, setSpeechSupported] = useState(true)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [result, setResult] = useState(null)
  const [copied, setCopied] = useState(false)
  const [speaking, setSpeaking] = useState(false)
  const recognitionRef = useRef(null)

  useEffect(() => {
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition
    if (!SR) {
      setSpeechSupported(false)
      return
    }
    const rec = new SR()
    rec.lang = speechLang
    rec.interimResults = true
    rec.continuous = false
    rec.onresult = (event) => {
      let finalText = ''
      let interim = ''
      for (let i = event.resultIndex; i < event.results.length; i++) {
        if (event.results[i].isFinal) finalText += event.results[i][0].transcript
        else interim += event.results[i][0].transcript
      }
      if (finalText) {
        const clean = finalText.trim()
        setTranscript(clean)
        setProblem(clean)
      } else {
        setTranscript(interim)
      }
    }
    rec.onend = () => setListening(false)
    rec.onerror = (event) => {
      setListening(false)
      if (event.error === 'not-allowed') {
        setError('Mic ki permission nahi mili — browser ke address bar se mic allow karo, ya example try karo.')
      } else if (event.error !== 'aborted' && event.error !== 'no-speech') {
        setError('Mic se sun nahi paya (' + event.error + ') — dobara try karo ya type karke poochho.')
      }
    }
    recognitionRef.current = rec
    return () => {
      try { rec.abort() } catch { /* ignore */ }
    }
  }, [speechLang])

  const toggleMic = () => {
    const rec = recognitionRef.current
    if (!rec) return
    if (listening) {
      rec.stop()
      return
    }
    setError('')
    setTranscript('')
    try {
      rec.start()
      setListening(true)
    } catch {
      setError('Mic start nahi hua — dobara try karo.')
    }
  }

  const solve = async (text) => {
    const q = (text !== undefined ? text : problem).trim()
    if (!q) {
      setError('Pehle mic pe bolo, type karo, ya ek example chuno.')
      return
    }
    setLoading(true)
    setError('')
    setResult(null)
    setCopied(false)
    try {
      const res = await fetch('/api/solve', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ problem: q }),
      })
      if (!res.ok) throw new Error('Server error ' + res.status)
      setResult(await res.json())
    } catch {
      setError('Backend se jawab nahi mila — kya backend chal raha hai? (docker compose up, ya backend me uvicorn)')
    } finally {
      setLoading(false)
    }
  }

  const copyCode = async () => {
    if (!result) return
    try {
      await navigator.clipboard.writeText(result.code)
      setCopied(true)
      setTimeout(() => setCopied(false), 2000)
    } catch {
      setError('Copy nahi hua — code ko select karke manually copy kar lo.')
    }
  }

  const readAloud = () => {
    if (!result || !('speechSynthesis' in window)) return
    if (speaking) {
      window.speechSynthesis.cancel()
      setSpeaking(false)
      return
    }
    window.speechSynthesis.cancel()
    const text = result.explanation.map((e) => e.text).join(' ')
    const utter = new SpeechSynthesisUtterance(text)
    utter.lang = 'hi-IN'
    utter.rate = 0.95
    utter.onend = () => setSpeaking(false)
    utter.onerror = () => setSpeaking(false)
    setSpeaking(true)
    window.speechSynthesis.speak(utter)
  }

  const codeLines = result ? result.code.split('\n') : []

  return (
    <div className="page">
      <header className="header">
        <div className="logo">🎙️ Code Bol</div>
        <p className="tagline">Bol ke seekho — Speak it. Code it.</p>
        <p className="sub">
          Apni coding problem Hindi / Hinglish me bolo — working Python code milega,
          har line ki Hinglish explanation ke saath.
        </p>
      </header>

      <main className="card">
        <div className="mic-row">
          <button
            className={'mic-btn' + (listening ? ' listening' : '')}
            onClick={toggleMic}
            disabled={!speechSupported}
            aria-label="Mic se bolo"
          >
            {listening ? '⏹' : '🎙️'}
          </button>
          <div className="mic-text">
            <strong>
              {listening ? 'Sun raha hun… bolo!' : speechSupported ? 'Mic dabao aur apni problem bolo' : 'Is browser me mic nahi chalta'}
            </strong>
            <span>
              {listening
                ? 'Bolna khatam ho to ruk jao — transcript khud aa jayega.'
                : 'Chrome me sabse achha chalta hai. Mic nahi hai to neeche type karo ya example chuno.'}
            </span>
            <label className="lang-picker">
              Bhasha:&nbsp;
              <select value={speechLang} onChange={(e) => setSpeechLang(e.target.value)}>
                <option value="hi-IN">Hindi / Hinglish</option>
                <option value="en-IN">English</option>
              </select>
            </label>
          </div>
        </div>

        {!speechSupported && (
          <p className="hint">
            Tumhara browser Web Speech API support nahi karta. Chrome me kholo, ya neeche type karke / example se try karo.
          </p>
        )}

        {transcript && (
          <p className="transcript">“{transcript}”</p>
        )}

        <textarea
          className="problem-input"
          rows={2}
          value={problem}
          onChange={(e) => setProblem(e.target.value)}
          placeholder="Ya yahan type karo — jaise: do numbers ka sum nikalo"
        />

        <div className="actions">
          <button className="solve-btn" onClick={() => solve()} disabled={loading}>
            {loading ? 'Code ban raha hai…' : 'Code banao →'}
          </button>
        </div>

        <div className="examples">
          <span>Bina bole try karo:</span>
          {EXAMPLES.map((ex) => (
            <button key={ex.id} className="chip" onClick={() => { setProblem(ex.problem); solve(ex.problem) }}>
              {ex.label}
            </button>
          ))}
        </div>

        {error && <p className="error">{error}</p>}

        {result && (
          <section className="result">
            <div className="result-head">
              <span className={'mode-badge ' + (result.mode === 'live' ? 'live' : 'demo')}>
                {result.mode === 'live' ? '● Live • Gemini' : '● Demo mode'}
              </span>
              <span className="result-problem">“{result.problem}”</span>
            </div>
            {result.note && <p className="note">{result.note}</p>}

            <div className="code-head">
              <strong>Python code</strong>
              <button className="copy-btn" onClick={copyCode}>
                {copied ? '✓ Copy ho gaya' : '⧉ Copy code'}
              </button>
            </div>
            <pre className="code-block"><code>{result.code}</code></pre>

            <div className="explain-head">
              <strong>Line-by-line samjhao — Hinglish me</strong>
              <button className="speak-btn" onClick={readAloud}>
                {speaking ? '⏹ Sunna band karo' : '🔊 Suno'}
              </button>
            </div>
            <ol className="explain-list">
              {result.explanation.map((item) => (
                <li key={item.line}>
                  <span className="line-no">Line {item.line}</span>
                  <code className="line-code">{codeLines[item.line - 1] || ''}</code>
                  <span className="line-text">{item.text}</span>
                </li>
              ))}
            </ol>
          </section>
        )}
      </main>

      <footer className="footer">
        Team “The Traingle” — Bhaumik Bisht, Shivani Bomble, Vinit Jadhav • React + FastAPI + Gemini •
        Bina API key ke demo mode me chalta hai.
      </footer>
    </div>
  )
}
