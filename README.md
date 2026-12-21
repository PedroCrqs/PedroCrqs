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

Desenvolvedor **Back-end** no Rio de Janeiro focado em **APIs REST**, **pipelines de dados**, **automações** e **operações Linux/VPS** (`Python`, `Node.js`, `PostgreSQL`, `Docker`). Uno **7 anos de experiência no mercado imobiliário** à graduação em **Engenharia de Software** (`UNICESUMAR · 2026–2029`) para levar sistemas reais da regra de negócio à produção.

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

<details>
<summary><strong>Laboratórios de Cibersegurança (Santander · 37h / DIO)</strong></summary>
<br />

| Repositório | Escopo Defensivo |
| :--- | :--- |
| [**`dio-agent-guardai`**](https://github.com/PedroCrqs/dio-agent-guardai) | Skill `vulnerability-analysis` para agente de IA + demos Python de SQL Injection vulnerável vs. parametrizado |
| [**`dio-bruteforce-medusa-lab`**](https://github.com/PedroCrqs/dio-bruteforce-medusa-lab) | Lab isolado VirtualBox (`Kali → Metasploitable 2`) auditando FTP/Web/SMB com Nmap &amp; Medusa + mitigações |
| [**`dio-malware-simulation-lab`**](https://github.com/PedroCrqs/dio-malware-simulation-lab) | Simulação educacional em sandbox (`Fernet` + log visível de entrada) com trava `is_relative_to` e MITRE ATT&amp;CK |

</details>

---

### `// STACK & AMBIENTE`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,js,ts,c,nodejs,express,fastapi,django,angular,html,css,postgres,sqlite,docker,linux,bash,git,github,cloudflare,kali&perline=10&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=py,js,ts,c,nodejs,express,fastapi,django,angular,html,css,postgres,sqlite,docker,linux,bash,git,github,cloudflare,kali&perline=10&theme=light" />
    <img alt="Stack Técnica" src="https://skillicons.dev/icons?i=py,js,ts,c,nodejs,express,fastapi,django,angular,html,css,postgres,sqlite,docker,linux,bash,git,github,cloudflare,kali&perline=10&theme=dark" />
  </picture>
</p>

<p align="center">
  <sub>
    <strong>Dados, Ops &amp; Segurança:</strong> Pandas · spaCy (NLP) · PM2 · SSH/VPS · Medusa · Pentest &amp; Redes<br />
    <strong>Ambiente diário:</strong> Arch Linux (SwayFX) · Debian 13 VPS · Zed · VS Code · Vim · VirtualBox · Wakapi
  </sub>
</p>

---

### `// MÉTRICAS & ATIVIDADE`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api?username=PedroCrqs&locale=pt-br&show_icons=true&rank_icon=github&bg_color=0e131b&border_color=1d2635&title_color=34d399&icon_color=38bdf8&text_color=eef2f7" />
    <source media="(prefers-color-scheme: light)" srcset="https://github-stats-extended.vercel.app/api?username=PedroCrqs&locale=pt-br&show_icons=true&rank_icon=github&bg_color=ffffff&border_color=d0d7de&title_color=059669&icon_color=0284c7&text_color=1f2328" />
    <img height="170" alt="Estatísticas do GitHub" src="https://github-stats-extended.vercel.app/api?username=PedroCrqs&locale=pt-br&show_icons=true&rank_icon=github&bg_color=0e131b&border_color=1d2635&title_color=34d399&icon_color=38bdf8&text_color=eef2f7" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api/top-langs?username=PedroCrqs&locale=pt-br&layout=compact&langs_count=6&bg_color=0e131b&border_color=1d2635&title_color=34d399&text_color=eef2f7" />
    <source media="(prefers-color-scheme: light)" srcset="https://github-stats-extended.vercel.app/api/top-langs?username=PedroCrqs&locale=pt-br&layout=compact&langs_count=6&bg_color=ffffff&border_color=d0d7de&title_color=059669&text_color=1f2328" />
    <img height="170" alt="Linguagens Mais Usadas" src="https://github-stats-extended.vercel.app/api/top-langs?username=PedroCrqs&locale=pt-br&layout=compact&langs_count=6&bg_color=0e131b&border_color=1d2635&title_color=34d399&text_color=eef2f7" />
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
