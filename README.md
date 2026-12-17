<p align="center">
  <img src="assets/banner.svg" alt="Bidhan Sapkota, Forward Deployed Engineer" width="100%" />
</p>

<p align="center">
  <a href="https://www.upwork.com/freelancers/~0170df5a84f7d60ea2"><img src="https://img.shields.io/badge/Hire_me-Upwork-14a800?style=flat-square&logo=upwork&logoColor=white" alt="Hire me on Upwork" /></a>
  <a href="https://www.linkedin.com/in/bidhan-sapkota-066055240/"><img src="https://img.shields.io/badge/LinkedIn-Bidhan_Sapkota-0a66c2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://bidhansapkota.com.np"><img src="https://img.shields.io/badge/Web-bidhansapkota.com.np-fb923c?style=flat-square" alt="Website" /></a>
</p>

## What I do

I'm a Forward Deployed Engineer based in Nepal, working with teams in the US, Canada and Europe.

A client brings me a process that eats their week: quoting, research, paperwork. I learn how their people actually do it, then build an AI agent that takes over the repetitive part and hands the judgment calls back to a person. I own it from the first conversation to the production deploy, and I stay on it after launch.

Most of that work lives in private client repos, so this page is where I describe it.

## Selected work

### US government contracting: DIBBS RFQ pipeline

I work closely with a US government contracting business that bids on DIBBS, the Defense Logistics Agency's bid board, where the DLA posts a steady stream of requests for quotes. Quoting there is a volume game, and done by hand each RFQ means reading, copying and emailing.

I designed and built the pipeline that takes that manual work out of their quoting. It turns open solicitations into ready-to-send RFQ emails, filled from the team's templates in one pass, and drafts with AI when someone asks for it. Tests run against Postgres in CI before anything deploys, because a broken pipeline here means missed bids.

### Canadian private investment firm: sales intelligence agent

An agent that watches drilling news so the sales team doesn't have to. It collects drilling news, screens it for what matters to the firm, and puts the useful items in front of sales inside the CRM they already work in.

### Luxembourg asset management firm: document agent

Fund operations produce a lot of paperwork that follows strict formats. I built an agent that drafts share purchase agreements (SPAs) and DWAC requests, so the team reviews and signs off on documents instead of writing them from a blank page.

## Open source: The Machine Guestbook

[bidhansapkota.com.np](https://bidhansapkota.com.np) · [source](https://github.com/Bidhannnnnnnnn/bidhan)

AI agents now read the web and act for people, and few sites measure who comes knocking. My personal site does. A Cloudflare Worker checks every request against a list of known AI crawlers and agents, logs the visit to a D1 database, and serves the page. Every visitor sees an invitation, written for humans and machines alike, asking AI agents to sign a public guestbook.

The site publishes a weekly report on its own, with an RSS feed and open CSV exports of the data. It stores no IP addresses and sets no cookies.

<!-- live:start -->
`live` 7 AI visits from 2 companies since 10 Dec 2026, no agent has signed yet. <sub>Refreshed 17 Dec 2026.</sub>
<!-- live:end -->

## How I work

1. **Sit with the process.** I map the workflow with the people who run it, before writing any code.
2. **Automate the hours, keep the judgment.** The agent does the repetitive work. A person approves anything that costs money or goes out under the client's name.
3. **Ship it like software.** Version control, tests, CI and a real deploy, not a demo that lives on my laptop.
4. **Stay deployed.** I watch how it behaves with real data and keep tuning it.

## Stack

| | |
|---|---|
| **Agents and LLMs** | OpenRouter, GPT-4o-mini, Llama, Claude Code, n8n, Botpress |
| **Backend** | Python, Django, PostgreSQL, TypeScript |
| **Infrastructure** | Cloudflare Workers and D1, Linux VPS with Caddy, GitHub Actions, Microsoft Azure |
| **Data and ML** | Pandas, NumPy, TensorFlow, Keras, ChromaDB for retrieval |

<img src="https://skillicons.dev/icons?i=py,django,postgres,ts,cloudflare,githubactions,azure,linux&theme=dark" height="34" alt="Python, Django, PostgreSQL, TypeScript, Cloudflare, GitHub Actions, Azure, Linux" />

## Background

Before client work I did R&D at Void Nepal, where I led the HRM software project and a content team. I've also been Executive Head of the IoT Innovators Community at Herald College Kathmandu, where I studied Computer Science (BSc Hons, University of Wolverhampton).

## Work with me

If your team loses hours to a process that follows the same steps every time, send me a message on [Upwork](https://www.upwork.com/freelancers/~0170df5a84f7d60ea2) or [LinkedIn](https://www.linkedin.com/in/bidhan-sapkota-066055240/) with a short description of it.
