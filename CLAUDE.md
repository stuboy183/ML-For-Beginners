# CLAUDE.md — AI Assistant Guide for ML-For-Beginners

## Project Overview

This is **Microsoft's Machine Learning for Beginners** — a 12-week, 26-lesson open-source curriculum covering classic machine learning using primarily Scikit-learn. It does **not** cover deep learning (see the companion [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) repo for that).

- **License:** MIT
- **Primary language:** Python (with R and Julia alternatives for some lessons)
- **Quiz app:** Vue.js 2 SPA deployed to Azure Static Web Apps
- **Docs site:** Docsify-based, served from `index.html`

## Repository Structure

```
ML-For-Beginners/
├── 1-Introduction/          # Lessons 1–4: Intro to ML, ML history, fairness, ML techniques
├── 2-Regression/            # Lessons 5–8: Regression (linear, logistic, polynomial)
├── 3-Web-App/               # Lesson 9: Building a web app with Flask
├── 4-Classification/        # Lessons 10–13: Classification techniques
├── 5-Clustering/            # Lessons 14–15: Clustering (K-Means, etc.)
├── 6-NLP/                   # Lessons 16–20: Natural Language Processing
├── 7-TimeSeries/            # Lessons 21–23: Time series forecasting
├── 8-Reinforcement/         # Lessons 24–25: Reinforcement learning
├── 9-Real-World/            # Lessons 26–27: Real-world ML + model debugging
├── quiz-app/                # Vue.js quiz application (deployed to Azure)
├── sketchnotes/             # Visual summaries (PNG) for each section
├── translations/            # Root-level translated content
├── translated_images/       # Localized images
├── pdf/                     # PDF exports of the curriculum
├── docs/                    # Docsify sidebar/navigation
├── images/                  # Repo-level images and banners
├── .devcontainer/           # Dev container config (Python 3 + linting tools)
├── .github/workflows/       # CI/CD (Azure Static Web Apps, stale/lock bots, SLSA)
├── package.json             # Root: docsify-to-pdf conversion tool
├── index.html               # Docsify landing page
└── docsifytopdf.js          # PDF conversion script
```

## Lesson Directory Convention

Every lesson follows this structure:

```
[Section]/[Number]-[LessonName]/
├── README.md              # Main lesson content (English)
├── assignment.md          # Student assignment with grading rubric
├── notebook.ipynb         # Jupyter notebook (starter/template)
├── images/                # Lesson-specific images
├── solution/              # Solution code
│   ├── notebook.ipynb     # Completed solution notebook
│   ├── R/                 # R Markdown alternative (.Rmd, .html)
│   └── Julia/             # Julia alternative (some lessons)
├── translations/          # Translated lesson files
│   ├── README.[lang].md
│   └── assignment.[lang].md
└── data/                  # Lesson-specific datasets (some lessons)
```

**Naming:** Section directories use `[Number]-[Name]` format (e.g., `2-Regression`). Lesson subdirectories use `[Number]-[LessonName]` (e.g., `1-Tools`).

## Key Technologies

| Component | Stack |
|-----------|-------|
| ML code | Python 3, Scikit-learn, Pandas, NumPy |
| Notebooks | Jupyter (.ipynb) |
| Web app lesson | Flask |
| Quiz app | Vue.js 2, Vue Router, Vue-i18n |
| Quiz app build | `vue-cli-service` (build → `dist/`) |
| Documentation | Docsify |
| PDF export | `docsify-to-pdf` (npm) |
| Dev container | Python 3 with pylint, black, flake8, mypy |
| CI/CD | GitHub Actions → Azure Static Web Apps |

## Common Commands

### Quiz App (in `quiz-app/`)

```bash
npm install          # Install dependencies
npm run serve        # Local dev server
npm run build        # Production build → dist/
npm run lint         # ESLint (Vue + recommended rules)
```

### PDF Conversion (root)

```bash
npm install          # Install docsify-to-pdf
npm run convert      # Generate PDF from docs
```

### Docsify Local Preview (root)

```bash
npx docsify-cli serve .   # Serves docs at localhost:3000
```

## CI/CD & Deployment

- **Quiz app** deploys to Azure Static Web Apps via `.github/workflows/azure-static-web-apps-gray-sand-07a10f403.yml`
  - Triggers on push to `main` and on PRs
  - App source: `/quiz-app`, output: `dist`
  - Deployed URL: `gray-sand-07a10f403.1.azurestaticapps.net`
- **Stale bot** (`.github/workflows/stale.yml`) — marks inactive issues/PRs
- **Lock bot** (`.github/workflows/lock.yml`) — locks closed issues
- **SLSA provenance** (`.github/workflows/generator-generic-ossf-slsa3-publish.yml`)

## Quiz System

- **52 quizzes** total (pre-lecture + post-lecture for each of 26 lessons)
- **3 questions per quiz**, multiple choice with `isCorrect` boolean
- Quiz data lives in JSON translation files: `quiz-app/src/assets/translations/[lang].json`
- Quiz URLs: `https://gray-sand-07a10f403.1.azurestaticapps.net/quiz/[id]/`
- Localized via `?loc=[lang]` query parameter (e.g., `?loc=fr`)
- Supported languages: `en`, `fr`, `it`, `ja`, `ptbr`, `tr`, `es`
- Language registry: `quiz-app/src/assets/translations/index.js`

### Quiz JSON Format

```json
{
  "id": 1,
  "title": "Introduction to ML: Pre-Lecture Quiz",
  "quiz": [
    {
      "questionText": "What is machine learning?",
      "answerOptions": [
        { "answerText": "Answer A", "isCorrect": "false" },
        { "answerText": "Answer B", "isCorrect": "true" },
        { "answerText": "Answer C", "isCorrect": "false" }
      ]
    }
  ]
}
```

## Translation / Localization

- **Human translation only** — machine translation is not accepted
- Translated files use ISO 639-1 codes: `README.[lang].md`, `assignment.[lang].md`
- Each lesson and section has a `translations/` subdirectory
- See `TRANSLATIONS.md` for full guidelines
- When adding a new language:
  1. Translate Markdown lesson files
  2. Add quiz translations to `quiz-app/src/assets/translations/[lang].json`
  3. Register language in `quiz-app/src/assets/translations/index.js`
  4. Update `App.vue` language dropdown
  5. Add `?loc=[lang]` to quiz links in translated READMEs

## Conventions for AI Assistants

### Content Guidelines

- This is an **educational curriculum** — clarity and accessibility for beginners are paramount
- Lessons teach through **world cultures** and real-world datasets (cuisines, pumpkin pricing, hotel reviews, etc.)
- Each lesson README includes pre/post quiz links, learning objectives, and a structured walkthrough
- Assignments include a rubric (Outstanding / Adequate / Needs Improvement)

### Code Style

- Python: follow PEP 8; the dev container includes `black`, `flake8`, and `pylint`
- Notebooks should include explanatory markdown cells between code cells
- Keep notebook code beginner-friendly — prefer explicit over clever
- Solutions go in `solution/` subdirectories, not in the main lesson notebook

### What NOT to Change

- Do not modify quiz IDs — they are referenced by URL across all lesson READMEs and translations
- Do not rename lesson directories — URLs and cross-references depend on the current structure
- Do not use machine translation for any content
- Do not add deep learning content — this curriculum covers classic ML only

### Adding a New Lesson

1. Create directory following `[Number]-[LessonName]` convention
2. Include: `README.md`, `assignment.md`, `notebook.ipynb`, `solution/notebook.ipynb`
3. Add images to an `images/` subdirectory
4. Create pre-lecture and post-lecture quizzes (3 questions each) in `quiz-app/src/assets/translations/en.json`
5. Link quizzes from the lesson README using the standard URL format
6. Update the section's `README.md` to list the new lesson
7. Update the root `README.md` lesson table

### Key Files to Know

| File | Purpose |
|------|---------|
| `README.md` | Main project documentation and lesson index |
| `CONTRIBUTING.md` | Contribution guidelines and CLA info |
| `TRANSLATIONS.md` | Translation process and rules |
| `for-teachers.md` | Guidance for educators using the curriculum |
| `CODE_OF_CONDUCT.md` | Microsoft Open Source Code of Conduct |
| `SECURITY.md` | Security vulnerability reporting |
| `quiz-app/src/assets/translations/en.json` | English quiz data (source of truth) |
| `.github/workflows/azure-static-web-apps-*.yml` | Quiz app deployment pipeline |
