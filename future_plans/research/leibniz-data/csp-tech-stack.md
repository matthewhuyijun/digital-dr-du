# Leibniz Tech Stack (from CSP Header)

_Extracted from Content-Security-Policy response header_

## Confirmed Stack

| Category | Service | Evidence |
|----------|---------|----------|
| Hosting | Vercel | vitals.vercel-insights.com, Next.js App Router |
| Backend/DB | Supabase | *.supabase.co (REST + WebSocket) |
| Realtime | Supabase Realtime | wss://*.supabase.co |
| Payments | Stripe | js.stripe.com, api.stripe.com, Stripe Elements (iframe) |
| Analytics | Vercel Analytics | va.vercel-scripts.com |
| Scheduling | Calendly | assets.calendly.com (B2B demo booking?) |
| IP Detection | ipify.org | api.ipify.org |
| CDN | jsdelivr + cdnjs | cdn.jsdelivr.net, cdncdnjs.cloudflare.com |
| Auth | Google OAuth | lh3.googleusercontent.com (Google avatars) |
| Fonts | Google + custom | Computer Modern LaTeX fonts + cdnjs |

## Key Observations

- **All AI/OCR is server-side** — no OpenRouter or OCR domain in CSP. AI calls go through Supabase Edge Functions, never hit the browser.
- **Stripe Elements** — embedded payment form, not redirect-based. Professional B2C setup.
- **Calendly** — suggests they do sales demos or school onboarding (B2B confirmation).
- **Google OAuth** — social login supported, avatars pulled from Google.
- **Supabase is everything** — DB, auth, storage, realtime, edge functions. Same stack we're planning.
