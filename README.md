# 🤖 WhatsApp AI Website Generator

> **ElevateBox Internship Screening Task**
> Send a WhatsApp message → receive a live website URL in < 3 minutes. Zero manual steps.

---

## 🎯 What This Does

| Step | What Happens |
|------|-------------|
| 1 | User sends WhatsApp message: *"I want a restaurant website for Bella Italia"* |
| 2 | Twilio webhook receives it; bot instantly acknowledges |
| 3 | AI (Groq / Ollama / OpenAI) extracts structured requirements as JSON |
| 4 | Website generator creates full HTML/CSS/JS site (responsive, SEO-ready, Lighthouse 90+) |
| 5 | Netlify API deploys the zip in seconds |
| 6 | User receives: *"🎉 Your website is live! https://bella-italia-abc123.netlify.app"* |

**Total time: 60–120 seconds.**

---

## 🏗️ Tech Stack & Rationale

| Layer | Choice | Why |
|-------|--------|-----|
| **Backend** | Python + Flask | Lightweight, quick to iterate, great ecosystem for AI/HTTP work |
| **WhatsApp** | Twilio WhatsApp Sandbox | No Business API approval needed; reliable webhooks; free sandbox |
| **AI** | Groq (primary) + Ollama (local fallback) | Groq is free-tier, fastest inference; Ollama for zero-cost local dev |
| **Website Gen** | Pure Python → HTML/CSS/JS | No build step, no Node.js dep, deploys instantly as static files |
| **CSS** | Custom (no framework) | Full control, 0 external dependencies in deployed sites |
| **Hosting** | Netlify Drop API | Single ZIP POST, unique subdomain, HTTPS, free tier |
| **Fallback hosting** | GitHub Pages | Pure git; works when Netlify is unavailable |

---

## 📁 Repository Structure

```
whatsapp-website-generator/
├── app.py                    # Flask app factory & entrypoint
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example              # Template — copy to .env
├── .gitignore
│
├── src/
│   ├── whatsapp/
│   │   └── webhook.py        # Twilio webhook handler, background worker
│   ├── ai/
│   │   └── processor.py      # Groq / Ollama / OpenAI / heuristic fallback
│   ├── generator/
│   │   ├── engine.py         # Orchestrates HTML/CSS/JS generation
│   │   ├── content.py        # AI-powered copy generation
│   │   ├── sections.py       # Per-section HTML builders
│   │   └── styles.py         # Color schemes & font pairs
│   ├── deployment/
│   │   ├── netlify.py        # Netlify zip deploy
│   │   └── github_pages.py   # GitHub Pages alternative
│   └── utils/
│       └── helpers.py
│
├── tests/
│   └── test_generator.py     # Unit tests (pytest)
│
└── docs/
    ├── ARCHITECTURE.md
    └── DEMO.md
```

---

## ⚡ Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/YOUR_USERNAME/whatsapp-website-generator.git
cd whatsapp-website-generator

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your API keys (see below)
```

**Minimum required keys:**

```bash
TWILIO_ACCOUNT_SID=ACxxxxx
TWILIO_AUTH_TOKEN=xxxxx
GROQ_API_KEY=gsk_xxxxx           # or OLLAMA_MODEL if using local Ollama
NETLIFY_AUTH_TOKEN=nfp_xxxxx
```

### 3. Start the Server

```bash
python app.py
# Server running on http://0.0.0.0:5000
```

### 4. Expose Locally with ngrok

```bash
ngrok http 5000
# Copy the https URL, e.g. https://abc123.ngrok.io
```

### 5. Set Twilio Webhook

In [Twilio Console](https://console.twilio.com/) → Messaging → WhatsApp Sandbox → "When a message comes in":

```
https://abc123.ngrok.io/webhook
```

### 6. Test!

Send a WhatsApp message to the Twilio sandbox number:
```
I need a website for my Italian restaurant, Bella Italia
```

Within 2 minutes you'll receive a live URL back.

---

## 🔑 Getting API Keys

### Twilio (WhatsApp)
1. Sign up at [twilio.com](https://www.twilio.com/)
2. Go to **Messaging → Try it out → Send a WhatsApp message**
3. Copy `ACCOUNT_SID` and `AUTH_TOKEN` from your dashboard

### Groq (AI — free, no credit card)
1. Sign up at [groq.com](https://console.groq.com/)
2. Create API key under **API Keys**

### Netlify (Hosting)
1. Sign up at [netlify.com](https://www.netlify.com/)
2. Go to **User Settings → Applications → Personal Access Tokens**
3. Create token with full scope

### Ollama (Local — fully free)
```bash
# Install from https://ollama.ai/download
ollama pull llama3.2
ollama serve
# Set AI_PROVIDER=ollama in .env
```

---

## 🧪 Running Tests

```bash
pytest tests/ -v
```

All tests use mock providers — no API keys required for testing.

---

## 🐳 Docker

```bash
# Build and run
docker-compose up --build

# Or without docker-compose
docker build -t wa-gen .
docker run -p 5000:5000 --env-file .env wa-gen
```

---

## 🌐 Supported Website Types

| Type | Sections Generated |
|------|--------------------|
| 🍽️ Restaurant | Hero, About, Menu, Gallery, Testimonials, Contact |
| 🥐 Bakery | Hero, About, Menu, Gallery, Testimonials, Contact |
| 📸 Portfolio | Hero, About, Portfolio, Testimonials, Contact |
| ✍️ Blog | Hero, About, Blog, FAQ, Contact |
| 🛍️ E-commerce | Hero, Services, Pricing, Testimonials, FAQ, Contact |
| 💼 Business | Hero, About, Services, Testimonials, Pricing, Contact |
| 🏢 Agency | Hero, About, Services, Portfolio, Testimonials, Contact |

---

## 🎨 Design Features

Every generated website includes:
- ✅ **Responsive** — mobile-first, tested 320px → 1440px
- ✅ **Fast** — pure static HTML/CSS/JS, no framework overhead
- ✅ **SEO-ready** — meta tags, Open Graph, JSON-LD structured data
- ✅ **Accessible** — semantic HTML, ARIA labels, keyboard nav
- ✅ **Animated** — scroll-reveal, sticky nav, FAQ accordion
- ✅ **7 colour schemes** — warm, cool, blue, green, purple, red, neutral
- ✅ **5 style themes** — modern, classic, minimal, bold, elegant

---

## 📝 Example WhatsApp Flows

### Restaurant
**User:** `I need a website for my Italian restaurant, Bella Italia`

**Bot (instant):** `⏳ Got it! I'm building your website now... This usually takes 1–3 minutes.`

**Bot (2 min later):**
```
🎉 Your website is live!

🔗 https://bella-italia-a3f9c2.netlify.app

Bella Italia includes:
  ✅ Hero
  ✅ Menu
  ✅ About
  ✅ Gallery
  ✅ Contact

Want changes? Just tell me!
```

### Portfolio
**User:** `Build me a photography portfolio`

**Bot:** `🎉 Done! https://portfolio-xyz123.netlify.app`

---

## ⚠️ Limitations

- Voice message support not yet implemented (bonus feature planned)
- Netlify free tier: 100 sites max / 100GB bandwidth/month
- Groq free tier: 30 req/min — add rate limiting for high volume
- No persistent conversation memory (stateless between messages)
- Images are emoji placeholders; Unsplash API integration is optional

---

## 🔭 Future Improvements

- [ ] Voice message transcription (Whisper API)
- [ ] Website editing via follow-up messages ("make the header blue")
- [ ] Redis job queue for concurrent request handling
- [ ] Template library (3+ design variants per site type)
- [ ] AI logo generation (Stable Diffusion)
- [ ] Custom domain mapping via Cloudflare API
- [ ] Analytics dashboard for generated sites
- [ ] Multi-language support (Hindi, Tamil, etc.)

---

## 📹 Demo Video

[See DEMO.md](docs/DEMO.md)

---

## 📄 License

MIT — built for ElevateBox internship screening.

---

**Questions?** Email: hr@elevatebox.in

**Built with ❤️ — ElevateBox, Hyderabad**
