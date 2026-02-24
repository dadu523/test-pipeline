# 🏋️ WorkoutTracker Pro

**AI-generierte personalisierte Home-Workouts**

---

## 🚀 Quick Start

### 1. Dependencies installieren
```bash
npm install
```

### 2. Environment Variables setzen
```bash
cp .env.example .env.local
# Bearbeite .env.local mit deinen Keys
```

### 3. Database Setup
```bash
npm run db:push
```

### 4. Development Server starten
```bash
npm run dev
```

Öffne [http://localhost:3000](http://localhost:3000)

---

## 📋 Tech Stack

- **Framework:** Next.js 14 (App Router)
- **Language:** TypeScript 5
- **Styling:** TailwindCSS 3
- **Database:** PostgreSQL (Supabase)
- **ORM:** Prisma 6
- **Auth:** Auth.js v5
- **AI:** Google Gemini API
- **Validation:** Zod

---

## 🎯 Current Status

**Sprint:** 1 (MVP Core)  
**Current Story:** 1.1 – User Registration  
**Progress:** Setup complete, ready for implementation

---

## 📁 Project Structure

```
workout-tracker/
├── app/
│   ├── (auth)/          # Login, Register
│   ├── (main)/          # Dashboard, Workout, Profile
│   ├── onboarding/
│   └── api/auth/        # Auth.js routes
├── components/
│   ├── ui/              # Base components
│   └── shared/
├── lib/                 # Utilities
├── actions/             # Server Actions
├── prisma/              # Database schema
└── types/               # TypeScript types
```

---

## 🧪 Testing

```bash
# Unit Tests
npm test

# E2E Tests (coming soon)
npm run test:e2e
```

---

## 📖 Documentation

- [Product Brief](../_bmad-output/planning-artifacts/product-brief.md)
- [PRD](../_bmad-output/planning-artifacts/prd.md)
- [Architecture](../_bmad-output/planning-artifacts/architecture.md)

---

## 🤝 Contributing

Dies ist ein **Test-Projekt** für die BMad + Codex Pipeline.

**Workflow:**
1. Planning → BMad Agents
2. Implementation → Codex CLI
3. Review → Gemini
4. Reflection → Instruction Reflector Prompt

---

*Erstellt: 2026-02-22*  
*Status: Test/Development*
