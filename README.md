<div align="right">
  <a href="./README.md"><img src="https://img.shields.io/badge/IDIOMA-PT--BR%20(ativo)-10b981?style=flat-square" alt="Português (ativo)" /></a>
  <a href="./README.en.md"><img src="https://img.shields.io/badge/EN-Read%20in%20English-0e131b?style=flat-square&logoColor=white" alt="Read in English" /></a>
</div>

<p align="center">
  <a href="https://pedrocerqueira.io">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-banner-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/hero-banner-light.svg" />
      <img alt="Pedro Cerqueira — Desenvolvedor Back-end" src="./assets/hero-banner-dark.svg" width="100%" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://pedrocerqueira.io">
    <img src="https://img.shields.io/badge/Portf%C3%B3lio-pedrocerqueira.io-10b981?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfólio — pedrocerqueira.io" />
  </a>
  <a href="https://www.linkedin.com/in/pedrocrq/">
    <img src="https://img.shields.io/badge/LinkedIn-pedrocrq-0A66C2?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0id2hpdGUiPjxwYXRoIGQ9Ik0xOSAzYTIgMiAwIDAgMSAyIDJ2MTRhMiAyIDAgMCAxLTIgMkg1YTIgMiAwIDAgMS0yLTJWNWEyIDIgMCAwIDEgMi0yaDE0bS0uNSAxNS41di01LjNhMy4yNiAzLjI2IDAgMCAwLTMuMjYtMy4yNmMtLjg1IDAtMS44NC41Mi0yLjI4IDEuM3YtMS4xMWgtMi43OXY4LjM3aDIuNzl2LTQuOTNjMC0uNzcuNjItMS40IDEuMzktMS40YTEuNCAxLjQgMCAwIDEgMS40IDEuNHY0LjkzaDIuNzVNNi44OCA4LjU2YTEuNjggMS42OCAwIDAgMCAxLjY4LTEuNjhjMC0uOTMtLjc1LTEuNjktMS42OC0xLjY5YTEuNjkgMS42OSAwIDAgMC0xLjY5IDEuNjljMCAuOTMuNzYgMS42OCAxLjY5IDEuNjhtMS4zOSA5Ljk0di04LjM3SDUuNXY4LjM3aDIuNzd6Ii8%2BPC9zdmc%2B" alt="LinkedIn — pedrocrq" />
  </a>
  <a href="https://pedrocerqueira.io/CV-Pedro-Cerqueira.pdf">
    <img src="https://img.shields.io/badge/Curr%C3%ADculo-Baixar%20PDF-38bdf8?style=for-the-badge&logo=readthedocs&logoColor=080b10" alt="Baixar CV em PDF" />
  </a>
  <a href="mailto:pedrocerqueira0506@gmail.com">
    <img src="https://img.shields.io/badge/E--mail-Contato-1d2635?style=for-the-badge&logo=gmail&logoColor=34d399" alt="Enviar e-mail" />
  </a>
  <img src="https://komarev.com/ghpvc/?username=PedroCrqs&style=for-the-badge&color=0e131b&label=VISITAS" alt="Visitas no perfil" />
</p>

Desenvolvedor **Back-end** no Rio de Janeiro, estudante de **Engenharia de Software** (`UNICESUMAR · 2026–2029`), especializado na construção de **APIs REST**, **pipelines de dados**, **automações** e **sistemas em produção em servidores Linux/VPS** utilizando **Python**, **Node.js**, **PostgreSQL** e **Docker**.

<details>
<summary><strong>Formação, Certificações &amp; Idiomas</strong></summary>
<br />

- **Graduação:** Engenharia de Software (cursando) — *UNICESUMAR (2026 – 2029)*
- **Certificações:** Santander Cibersegurança do Zero à Prática (37h / DIO) · Bootcamp Python Santander 2025 (1º e 2º sem. — Ciência de Dados / DIO) · Accenture Análise e Automação com Python (DIO) · Git &amp; GitHub (DIO) · Prompt Responsável (Santander Open Academy)
- **Idiomas:** Português *(Nativo)* · Inglês *(Intermediário)*

</details>

---

### `// SISTEMAS_EM_PRODUÇÃO`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/ecosystem-arch-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/ecosystem-arch-light.svg" />
    <img alt="Arquitetura dos 4 sistemas em produção na VPS Linux" src="./assets/ecosystem-arch-dark.svg" width="100%" />
  </picture>
</p>

| Sistema | Papel em Produção | Links |
| :--- | :--- | :--- |
| **`sentinel_bot`** | Pipeline EDA em 4 serviços (`Node.js → RabbitMQ → Python/spaCy → Neo4j`) com 96 testes e custo zero de LLM | [Repo](https://github.com/PedroCrqs/sentinel_bot) · [Arquitetura](https://pedrocerqueira.io/projects/sentinel-bot/) |
| **`wpp-scheduler`** | Disparador multi-conta (`3× Docker`) com reserva atômica `ON CONFLICT`, 5 camadas anti-ban e watchdog | [Repo](https://github.com/PedroCrqs/wpp-scheduler) · [Arquitetura](https://pedrocerqueira.io/projects/wpp-scheduler/) |
| **`site-de-parcerias`** | API REST Express 5 (`majesto-parcerias.com.br`) com JOINs SQL, cache TTL 12h (Drive v3) e Cloudflare Tunnel | [Repo](https://github.com/PedroCrqs/site-de-parcerias) · [Arquitetura](https://pedrocerqueira.io/projects/site-de-parcerias/) |
| **`imoveis-database`** | Núcleo PostgreSQL 16 (10 tabelas) + CLI interativa Python Rich TUI (`psycopg3`, 14 ops CRUD e sync `rclone`) | [Repo](https://github.com/PedroCrqs/imoveis-database) · [Arquitetura](https://pedrocerqueira.io/projects/imoveis-database/) |

---

### `// STACK & AMBIENTE`

| Camada | Tecnologias &amp; Competências |
| :--- | :--- |
| **`lang/*` Linguagens** | ![Python](https://img.shields.io/badge/Python-0e131b?style=flat-square&logo=python&logoColor=34d399) ![JavaScript](https://img.shields.io/badge/JavaScript_ES6+-0e131b?style=flat-square&logo=javascript&logoColor=fbbf24) ![TypeScript](https://img.shields.io/badge/TypeScript-0e131b?style=flat-square&logo=typescript&logoColor=38bdf8) ![SQL](https://img.shields.io/badge/SQL-0e131b?style=flat-square&logo=postgresql&logoColor=38bdf8) ![C](https://img.shields.io/badge/C-0e131b?style=flat-square&logo=c&logoColor=9aa7b8) |
| **`api/*` Back-end &amp; APIs** | ![Node.js](https://img.shields.io/badge/Node.js-0e131b?style=flat-square&logo=nodedotjs&logoColor=34d399) ![Express](https://img.shields.io/badge/Express-0e131b?style=flat-square&logo=express&logoColor=eef2f7) ![FastAPI](https://img.shields.io/badge/FastAPI-0e131b?style=flat-square&logo=fastapi&logoColor=34d399) ![Django](https://img.shields.io/badge/Django-0e131b?style=flat-square&logo=django&logoColor=34d399) ![APIs RESTful](https://img.shields.io/badge/APIs_RESTful-0e131b?style=flat-square&logo=openapiinitiative&logoColor=38bdf8) |
| **`db/*` Bancos &amp; Dados** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-0e131b?style=flat-square&logo=postgresql&logoColor=38bdf8) ![SQLite](https://img.shields.io/badge/SQLite-0e131b?style=flat-square&logo=sqlite&logoColor=38bdf8) ![Pandas](https://img.shields.io/badge/Pandas-0e131b?style=flat-square&logo=pandas&logoColor=a78bfa) ![spaCy](https://img.shields.io/badge/spaCy_NLP-0e131b?style=flat-square&logo=spacy&logoColor=38bdf8) |
| **`ui/*` Front-end** | ![Angular](https://img.shields.io/badge/Angular-0e131b?style=flat-square&logo=angular&logoColor=fb7185) ![HTML5](https://img.shields.io/badge/HTML5-0e131b?style=flat-square&logo=html5&logoColor=fb923c) ![CSS3](https://img.shields.io/badge/CSS3-0e131b?style=flat-square&logo=css&logoColor=38bdf8) |
| **`ops/*` Infra &amp; DevOps** | ![Docker](https://img.shields.io/badge/Docker-0e131b?style=flat-square&logo=docker&logoColor=38bdf8) ![Linux](https://img.shields.io/badge/Linux_%26_Bash-0e131b?style=flat-square&logo=gnubash&logoColor=34d399) ![PM2](https://img.shields.io/badge/PM2-0e131b?style=flat-square&logo=pm2&logoColor=a78bfa) ![Cloudflare Tunnel](https://img.shields.io/badge/Cloudflare_Tunnel-0e131b?style=flat-square&logo=cloudflare&logoColor=fbbf24) ![SSH](https://img.shields.io/badge/SSH_%26_VPS-0e131b?style=flat-square&logo=linux&logoColor=eef2f7) ![Git](https://img.shields.io/badge/Git_%26_Git_Flow-0e131b?style=flat-square&logo=git&logoColor=fb7185) |
| **`sec/*` Segurança &amp; Redes** | ![Kali Linux](https://img.shields.io/badge/Kali_Linux-0e131b?style=flat-square&logo=kalilinux&logoColor=38bdf8) ![Medusa](https://img.shields.io/badge/Medusa_%26_Pentest-0e131b?style=flat-square&logo=hackthebox&logoColor=34d399) ![Redes](https://img.shields.io/badge/Redes_%26_Mitiga%C3%A7%C3%A3o-0e131b?style=flat-square&logo=wireshark&logoColor=38bdf8) ![IA Segurança](https://img.shields.io/badge/IA_em_Seguran%C3%A7a-0e131b?style=flat-square&logo=owasp&logoColor=fbbf24) |
| **`env/*` Ambiente Diário** | ![Arch Linux](https://img.shields.io/badge/Arch_Linux_+_SwayFX-0e131b?style=flat-square&logo=archlinux&logoColor=38bdf8) ![Debian VPS](https://img.shields.io/badge/Debian_13_VPS-0e131b?style=flat-square&logo=debian&logoColor=fb7185) ![Zed](https://img.shields.io/badge/Zed-0e131b?style=flat-square&logo=zedindustries&logoColor=eef2f7) ![VS Code](https://img.shields.io/badge/VS_Code-0e131b?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0iIzM4YmRmOCI%2BPHBhdGggZD0iTTE3LjU4MyAyLjI2YTEuNSAxLjUgMCAwIDEgMS45MTcuMjhsMi4yIDIuMmExLjUgMS41IDAgMCAxIDAgMi4xMkwxNy45IDEwLjY2bDMuOCAzLjhhMS41IDEuNSAwIDAgMSAwIDIuMTJsLTIuMiAyLjJhMS41IDEuNSAwIDAgMS0xLjkxNy4yOEwxMCAxMy43bC01LjM1IDQuMWExIDEgMCAwIDEtMS4zLS4wOGwtMS4xLTEuMWExIDEgMCAwIDEgLjA1LTEuNDZMNi42IDEyIDIuMyA4Ljg0YTEgMSAwIDAgMS0uMDUtMS40NmwxLjEtMS4xYTEgMSAwIDAgMSAxLjMtLjA4TDEwIDEwLjNsNy41ODMtOC4wNHpNMTcgNy40IDEyLjYgMTIgMTcgMTYuNlY3LjR6Ii8%2BPC9zdmc%2B) ![Vim](https://img.shields.io/badge/Vim-0e131b?style=flat-square&logo=vim&logoColor=34d399) ![Wakapi](https://img.shields.io/badge/Wakapi-0e131b?style=flat-square&logo=wakatime&logoColor=34d399) |

---

### `// MÉTRICAS & ATIVIDADE`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api?username=PedroCrqs&locale=pt-br&show_icons=true&rank_icon=github&bg_color=0e131b&border_color=1d2635&title_color=34d399&icon_color=38bdf8&text_color=eef2f7" />
    <source media="(prefers-color-scheme: light)" srcset="https://github-stats-extended.vercel.app/api?username=PedroCrqs&locale=pt-br&show_icons=true&rank_icon=github&bg_color=ffffff&border_color=d0d7de&title_color=059669&icon_color=0284c7&text_color=1f2328" />
    <img height="172" alt="Estatísticas do GitHub" src="https://github-stats-extended.vercel.app/api?username=PedroCrqs&locale=pt-br&show_icons=true&rank_icon=github&bg_color=0e131b&border_color=1d2635&title_color=34d399&icon_color=38bdf8&text_color=eef2f7" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=PedroCrqs&locale=pt_BR&background=0e131b&border=1d2635&stroke=1d2635&ring=34d399&fire=38bdf8&currStreakNum=eef2f7&sideNums=eef2f7&currStreakLabel=34d399&sideLabels=9aa7b8&dates=6c7a8e" />
    <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com?user=PedroCrqs&locale=pt_BR&background=ffffff&border=d0d7de&stroke=d0d7de&ring=059669&fire=0284c7&currStreakNum=1f2328&sideNums=1f2328&currStreakLabel=059669&sideLabels=57606a&dates=6e7781" />
    <img height="172" alt="Sequência de Contribuições" src="https://streak-stats.demolab.com?user=PedroCrqs&locale=pt_BR&background=0e131b&border=1d2635&stroke=1d2635&ring=34d399&fire=38bdf8&currStreakNum=eef2f7&sideNums=eef2f7&currStreakLabel=34d399&sideLabels=9aa7b8&dates=6c7a8e" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api/top-langs?username=PedroCrqs&locale=pt-br&layout=compact&langs_count=6&bg_color=0e131b&border_color=1d2635&title_color=34d399&text_color=eef2f7" />
    <source media="(prefers-color-scheme: light)" srcset="https://github-stats-extended.vercel.app/api/top-langs?username=PedroCrqs&locale=pt-br&layout=compact&langs_count=6&bg_color=ffffff&border_color=d0d7de&title_color=059669&text_color=1f2328" />
    <img height="162" alt="Linguagens Mais Usadas" src="https://github-stats-extended.vercel.app/api/top-langs?username=PedroCrqs&locale=pt-br&layout=compact&langs_count=6&bg_color=0e131b&border_color=1d2635&title_color=34d399&text_color=eef2f7" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=PedroCrqs&theme=github_dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=PedroCrqs&theme=default" />
    <img height="162" alt="Gráfico de Contribuições" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=PedroCrqs&theme=github_dark" />
  </picture>
</p>

<!-- WAKAPI:START -->
```text
Telemetria Wakapi + CodeTime · Base Verificada
Total Registrado: 109+ h   |   Código Autoral: 99% (1% IA)
────────────────────────────────────────────────────────────────
Python           Back-end · NLP · TUI   ████████████░░░░░░░░░░░░  Principal
JavaScript       Node.js · Express 5    █████████░░░░░░░░░░░░░░░  Principal
SQL / PLpgSQL    PostgreSQL 16          ██████░░░░░░░░░░░░░░░░░░  Banco Core
Shell / Linux    VPS · Docker · Sway    ████░░░░░░░░░░░░░░░░░░░░  Operação
```
<!-- WAKAPI:END -->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PedroCrqs/PedroCrqs/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PedroCrqs/PedroCrqs/output/github-contribution-grid-snake.svg" />
    <img alt="Animação Snake da Grade de Contribuições" src="https://raw.githubusercontent.com/PedroCrqs/PedroCrqs/output/github-contribution-grid-snake-dark.svg" width="100%" />
  </picture>
</p>
