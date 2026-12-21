<div align="right">
  <a href="./README.md"><img src="https://img.shields.io/badge/PT--BR-Ler%20em%20Portugu%C3%AAs-0e131b?style=flat-square&logoColor=white" alt="Ler em Português" /></a>
  <a href="./README.en.md"><img src="https://img.shields.io/badge/LANG-EN%20(active)-10b981?style=flat-square" alt="English (active)" /></a>
</div>

<p align="center">
  <a href="https://pedrocerqueira.io">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-banner-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/hero-banner-light.svg" />
      <img alt="Pedro Cerqueira — Back-end Developer" src="./assets/hero-banner-dark.svg" width="100%" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://pedrocerqueira.io">
    <img src="https://img.shields.io/badge/Portfolio-pedrocerqueira.io-10b981?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio — pedrocerqueira.io" />
  </a>
  <a href="https://www.linkedin.com/in/pedrocrq/">
    <img src="https://img.shields.io/badge/LinkedIn-pedrocrq-0A66C2?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0id2hpdGUiPjxwYXRoIGQ9Ik0xOSAzYTIgMiAwIDAgMSAyIDJ2MTRhMiAyIDAgMCAxLTIgMkg1YTIgMiAwIDAgMS0yLTJWNWEyIDIgMCAwIDEgMi0yaDE0bS0uNSAxNS41di01LjNhMy4yNiAzLjI2IDAgMCAwLTMuMjYtMy4yNmMtLjg1IDAtMS44NC41Mi0yLjI4IDEuM3YtMS4xMWgtMi43OXY4LjM3aDIuNzl2LTQuOTNjMC0uNzcuNjItMS40IDEuMzktMS40YTEuNCAxLjQgMCAwIDEgMS40IDEuNHY0LjkzaDIuNzVNNi44OCA4LjU2YTEuNjggMS42OCAwIDAgMCAxLjY4LTEuNjhjMC0uOTMtLjc1LTEuNjktMS42OC0xLjY5YTEuNjkgMS42OSAwIDAgMC0xLjY5IDEuNjljMCAuOTMuNzYgMS42OCAxLjY5IDEuNjhtMS4zOSA5Ljk0di04LjM3SDUuNXY4LjM3aDIuNzd6Ii8%2BPC9zdmc%2B" alt="LinkedIn — pedrocrq" />
  </a>
  <a href="https://pedrocerqueira.io/CV-Pedro-Cerqueira.pdf">
    <img src="https://img.shields.io/badge/Resume-Download%20PDF-38bdf8?style=for-the-badge&logo=readthedocs&logoColor=080b10" alt="Download CV PDF" />
  </a>
  <a href="mailto:pedrocerqueira0506@gmail.com">
    <img src="https://img.shields.io/badge/Email-Contact-1d2635?style=for-the-badge&logo=gmail&logoColor=34d399" alt="Email Pedro Cerqueira" />
  </a>
  <img src="https://komarev.com/ghpvc/?username=PedroCrqs&style=for-the-badge&color=0e131b&label=VIEWS" alt="Profile views" />
</p>

**Back-end Developer** based in Rio de Janeiro focused on **REST APIs**, **data pipelines**, **automation**, and **Linux/VPS production systems** (`Python`, `Node.js`, `PostgreSQL`, `Docker`). Combining **7 years of real estate domain ownership** with **Software Engineering** (`UNICESUMAR · 2026–2029`) to take real systems from business rules to production.

<details>
<summary><strong>Education, Certifications &amp; Languages</strong></summary>
<br />

- **Degree:** B.Sc. in Software Engineering (in progress) — *UNICESUMAR (2026 – 2029)*
- **Certifications:** Santander Cybersecurity from Zero to Practice (37h / DIO) · Santander Python Bootcamp 2025 (1st &amp; 2nd sem. — Data Science / DIO) · Accenture Data Analysis &amp; Automation with Python (DIO) · Git &amp; GitHub (DIO) · Responsible Prompting (Santander Open Academy)
- **Languages:** Portuguese *(Native)* · English *(Intermediate)*

</details>

---

### `// PRODUCTION_SYSTEMS`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/ecosystem-arch-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/ecosystem-arch-light.svg" />
    <img alt="Architecture of 4 production systems running on Linux VPS" src="./assets/ecosystem-arch-dark.svg" width="100%" />
  </picture>
</p>

| System | Production Role | Links |
| :--- | :--- | :--- |
| **`sentinel_bot`** | 4-service EDA pipeline (`Node.js → RabbitMQ → Python/spaCy → Neo4j`), 96 unit tests, zero LLM API cost | [Repo](https://github.com/PedroCrqs/sentinel_bot) · [Case Study](https://pedrocerqueira.io/projects/sentinel-bot/) |
| **`wpp-scheduler`** | Multi-account broadcaster (`3× Docker`) with atomic `ON CONFLICT` locks, 5 anti-ban layers &amp; watchdog | [Repo](https://github.com/PedroCrqs/wpp-scheduler) · [Case Study](https://pedrocerqueira.io/projects/wpp-scheduler/) |
| **`site-de-parcerias`** | Express 5 REST API (`majesto-parcerias.com.br`) with SQL JOINs, 12h Drive v3 cache &amp; Cloudflare Tunnel | [Repo](https://github.com/PedroCrqs/site-de-parcerias) · [Case Study](https://pedrocerqueira.io/projects/site-de-parcerias/) |
| **`imoveis-database`** | PostgreSQL 16 core (10 tables) + Python Rich TUI CLI (`psycopg3`, 14 CRUD ops &amp; `rclone` media sync) | [Repo](https://github.com/PedroCrqs/imoveis-database) · [Case Study](https://pedrocerqueira.io/projects/imoveis-database/) |

<details>
<summary><strong>Cybersecurity Labs (Santander · 37h / DIO)</strong></summary>
<br />

| Repository | Defensive Scope |
| :--- | :--- |
| [**`dio-agent-guardai`**](https://github.com/PedroCrqs/dio-agent-guardai) | `vulnerability-analysis` AI agent skill + vulnerable vs. parameterized SQL Injection Python demos |
| [**`dio-bruteforce-medusa-lab`**](https://github.com/PedroCrqs/dio-bruteforce-medusa-lab) | Isolated VirtualBox host-only lab (`Kali → Metasploitable 2`) auditing FTP/Web/SMB with Nmap &amp; Medusa |
| [**`dio-malware-simulation-lab`**](https://github.com/PedroCrqs/dio-malware-simulation-lab) | Sandboxed educational Python simulation (`Fernet` + visible event log) with `is_relative_to` guards &amp; MITRE ATT&amp;CK |

</details>

---

### `// STACK & ENVIRONMENT`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,js,ts,c,nodejs,express,fastapi,django,angular,html,css,postgres,sqlite,docker,linux,bash,git,github,cloudflare,kali&perline=10&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=py,js,ts,c,nodejs,express,fastapi,django,angular,html,css,postgres,sqlite,docker,linux,bash,git,github,cloudflare,kali&perline=10&theme=light" />
    <img alt="Technical Stack" src="https://skillicons.dev/icons?i=py,js,ts,c,nodejs,express,fastapi,django,angular,html,css,postgres,sqlite,docker,linux,bash,git,github,cloudflare,kali&perline=10&theme=dark" />
  </picture>
</p>

<p align="center">
  <sub>
    <strong>Data, Ops &amp; Security:</strong> Pandas · spaCy (NLP) · PM2 · SSH/VPS · Medusa · Pentest &amp; Networks<br />
    <strong>Daily Workstation:</strong> Arch Linux (SwayFX) · Debian 13 VPS · Zed · VS Code · Vim · VirtualBox · Wakapi
  </sub>
</p>

---

### `// ANALYTICS & ACTIVITY`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api?username=PedroCrqs&show_icons=true&rank_icon=github&bg_color=0e131b&border_color=1d2635&title_color=34d399&icon_color=38bdf8&text_color=eef2f7" />
    <source media="(prefers-color-scheme: light)" srcset="https://github-stats-extended.vercel.app/api?username=PedroCrqs&show_icons=true&rank_icon=github&bg_color=ffffff&border_color=d0d7de&title_color=059669&icon_color=0284c7&text_color=1f2328" />
    <img height="170" alt="GitHub Stats" src="https://github-stats-extended.vercel.app/api?username=PedroCrqs&show_icons=true&rank_icon=github&bg_color=0e131b&border_color=1d2635&title_color=34d399&icon_color=38bdf8&text_color=eef2f7" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api/top-langs?username=PedroCrqs&layout=compact&langs_count=6&bg_color=0e131b&border_color=1d2635&title_color=34d399&text_color=eef2f7" />
    <source media="(prefers-color-scheme: light)" srcset="https://github-stats-extended.vercel.app/api/top-langs?username=PedroCrqs&layout=compact&langs_count=6&bg_color=ffffff&border_color=d0d7de&title_color=059669&text_color=1f2328" />
    <img height="170" alt="Top Languages" src="https://github-stats-extended.vercel.app/api/top-langs?username=PedroCrqs&layout=compact&langs_count=6&bg_color=0e131b&border_color=1d2635&title_color=34d399&text_color=eef2f7" />
  </picture>
</p>

<!-- WAKAPI:START -->
```text
Wakapi + CodeTime Telemetry · Verified Baseline
Total Logged: 109+ hrs   |   Authored Code Ratio: 99% (1% AI)
────────────────────────────────────────────────────────────────
Python           Back-end · NLP · TUI   ████████████░░░░░░░░░░░░  Primary
JavaScript       Node.js · Express 5    █████████░░░░░░░░░░░░░░░  Primary
SQL / PLpgSQL    PostgreSQL 16          ██████░░░░░░░░░░░░░░░░░░  Core DB
Shell / Linux    VPS · Docker · Sway    ████░░░░░░░░░░░░░░░░░░░░  Ops
```
<!-- WAKAPI:END -->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PedroCrqs/PedroCrqs/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PedroCrqs/PedroCrqs/output/github-contribution-grid-snake.svg" />
    <img alt="GitHub Contribution Grid Snake Animation" src="https://raw.githubusercontent.com/PedroCrqs/PedroCrqs/output/github-contribution-grid-snake-dark.svg" width="100%" />
  </picture>
</p>
