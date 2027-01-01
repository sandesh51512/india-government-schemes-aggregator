# India Government Schemes Aggregator (govSchemes)

A Python web app built with **Reflex** that puts Central and State government schemes from across India in one simple, easy-to-browse place—with direct links to official `.gov.in` portals so users can verify details and apply safely.

I built this as a first-year B.Tech mini-project to solve a real problem I noticed: scheme information is spread across dozens of portals and is often hard to search or understand quickly.

---

## Key Features

- **Search & Filters** — Search schemes by name, keyword, or ministry, and filter by level (Central / State), category, quick need, state, and deadline status.
- **Category & State Browsing** — Browse schemes for Farmers, Students, Business Owners, Women, and Senior Citizens (with Hindi labels), or pick a specific state.
- **Clear Scheme Cards** — View benefits, eligibility, age range, income criteria, launch year, deadline status, and last-updated info at a glance.
- **Step-by-Step Application Guide** — Expand any scheme card to see required documents and step-by-step instructions before visiting the official portal.
- **Shortlist Drawer** — Bookmark schemes you want to check later using the floating shortlist button (no login required).
- **Official Portal Links** — Every scheme redirects to its official government website with a reminder to verify details before applying.
- **Admin Review Panel** — Built-in panel to review catalogue freshness, deadline status, source verification, and pending scheme updates.

---

## Screenshots

| Home & Search | Stats & Verification Notice | Categories |
| :---: | :---: | :---: |
| ![Home Hero](docs/screenshots/01-home-hero.jpg) | ![Stats and Verification](docs/screenshots/02-stats-and-verification.jpg) | ![Categories](docs/screenshots/03-categories.jpg) |

| Scheme Finder & Filters | Scheme Card Details | Documents & Steps |
| :---: | :---: | :---: |
| ![Scheme Finder](docs/screenshots/04-scheme-finder-filters.jpg) | ![Scheme Card](docs/screenshots/05-scheme-card-details.jpg) | ![How to Apply Steps](docs/screenshots/06-how-to-apply-steps.jpg) |

---

## Project Structure

```text
india-government-schemes-aggregator/
├── .github/
│   └── workflows/
│       └── python-package.yml       # Basic lint & import check workflow
├── assets/
│   └── placeholder.svg              # Static placeholder graphic
├── docs/
│   ├── plan.md                      # Project checklist & notes
│   └── screenshots/                 # App UI screenshots
├── india_government_schemes_aggregator_app/
│   ├── __init__.py
│   ├── india_government_schemes_aggregator_app.py  # Main app entry point
│   ├── components/                  # Reusable UI sections & cards
│   │   ├── __init__.py
│   │   ├── admin_panel.py           # Admin review panel UI
│   │   ├── categories.py            # Citizen category cards
│   │   ├── footer.py                # Page footer
│   │   ├── hero.py                  # Hero section, search bar & stats
│   │   ├── navbar.py                # Sticky top navigation bar
│   │   ├── needs.py                 # Quick-need filter pills
│   │   ├── scheme_card.py           # Individual scheme card with expand view
│   │   ├── scheme_finder.py         # Search, level, sort & deadline filters
│   │   ├── scheme_sections.py       # Central & State scheme grids
│   │   ├── shortlist_drawer.py      # Saved schemes slide-over drawer
│   │   ├── states_grid.py           # Browse-by-state grid
│   │   └── verification_notice.py   # Official-source disclaimer banner
│   └── states/
│       ├── __init__.py
│       └── scheme_state.py          # App state, filters & 86+ scheme records
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
└── rxconfig.py
```

---

## Tech Stack

- **Language:** Python 3.10+
- **Web Framework:** [Reflex](https://reflex.dev/) (`0.9.6.post2`)
- **Styling:** Tailwind CSS v4 (via Reflex Tailwind plugin)
- **CI:** GitHub Actions (`flake8` syntax checks & import verification)

---

## Getting Started

1. **Clone the repository**

   ```bash
   git clone https://github.com/sandesh51512/india-government-schemes-aggregator.git
   cd india-government-schemes-aggregator
   ```

2. **Create and activate a virtual environment** *(recommended)*

   ```bash
   python -m venv .venv
   # On Windows
   .venv\Scripts\activate
   # On macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**

   ```bash
   reflex run
   ```

   Open the local URL printed in your terminal (usually `http://localhost:3000`).

---

## Disclaimer

`govSchemes` currently includes **86 curated Central and State government schemes** for discovery purposes (58 Central, 28 State). Because eligibility rules, benefits, and deadlines change frequently, please always confirm final details on the official government portal linked on each card before applying.

---

## Future Improvements

- Add a simple eligibility checker quiz (age, state, occupation, income)
- Support full Hindi and regional language UI translation
- Persist shortlisted schemes in browser local storage or a database
- Add automated unit tests for search and filtering logic
- Add voice search for better accessibility

---

## Author

**Sandesh Patil**  
GitHub: [@sandesh51512](https://github.com/sandesh51512)

## License

This project is licensed under the [MIT License](LICENSE).
