---
last_updated: 2026-04-15
---

# Leibniz ToS Analysis

## Tech Stack (extracted from ToS)
- **Supabase** — Database, authentication, file storage (Sydney, AU)
- **Vercel** — Application hosting, server-side API routes (Sydney, AU)
- **OpenRouter** — AI grading inference (stateless, zero retention, contractually prohibited from training on data)
- **Google / Microsoft** — OAuth SSO
- **Mailgun** — Transactional email (via Supabase Auth, US)
- **Stripe** — Payment processing (individual subscribers only; NOT used for school pilots)
- **Encryption**: TLS 1.2+ in transit, AES-256 at rest
- **Student IDs**: Pseudonymised UUIDs in analytical data
- **Data residency**: All persistent data in Sydney, AU

## B2B Compliance Burden (from ToS)
These are the things Leibniz has to deal because they sell to schools:

1. **School pilot agreements** — formal legal agreements with each school
2. **Email whitelist provisioning** — schools provide approved emails, auto-create accounts
3. **Role-based access control** — teachers only see their own classes, students only see their own data, students can only join their own school's classes
4. **School opt-out rights** — schools can opt out of having data in aggregate model tuning
5. **Breach notification** — 24-hour notification to schools under Privacy Act 1988 (Notifiable Data Breaches scheme)
6. **Data Processing Agreements (DPA)** — schools can request formal DPAs
7. **Deletion rights** — schools can request deletion of ALL school data at any time; cascading removal across all records
8. **Data isolation** — server-side API routes with role-based authorisation for every data access
9. **Academic integrity clauses** — can't share questions, can't screenshot, can't use for graded homework, actively monitors for distribution
10. **Legal infrastructure** — ABN registration, NSW jurisdiction, indemnification, Australian Consumer Law compliance

## What This Means for Digital Dr. Du
- **Our To C model avoids ALL of the above** — no school agreements, no DPA, no whitelisting, no role-based isolation, no 24-hour breach SLA, no opt-out mechanisms for third parties
- Our legal surface area is dramatically smaller
- Our ToS can be 80% shorter
- Our engineering doesn't need multi-tenant isolation or school-level data partitioning
- We don't need to worry about academic integrity monitoring (students use it voluntarily to study, not for exams)

## Their Access Tiers
- **School Pilot** — Pro access provisioned by school, no payment
- **Free (registered)** — Limited daily questions
- **Pro (individual)** — Unlimited, full features, billed via Stripe

## Key Clause: AI Data Safety
"Your data is never used to train AI models. AI providers are contractually prohibited from using API data for model training. Each grading request is processed statelessly and independently, with no retention by the AI provider."

This is important for us too — we should have similar guarantees when we build.
