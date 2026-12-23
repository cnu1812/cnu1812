# Vutukuri Sreenivas

**AI Engineer | Agentic AI, RAG, Evaluation and Observability**

[LinkedIn](https://www.linkedin.com/in/v-sreenivas-985088203) · [X](https://x.com/cnu1812) · [dev.to](https://dev.to/cnu1812) · [Email](mailto:cnu1812@gmail.com)

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=2600&pause=900&color=7AA2F7&center=true&vCenter=true&width=820&lines=I+build+agents+that+ship%2C+not+demos;RAG+%2B+evals+%2B+observability%2C+end+to+end;If+it+is+not+traced%2C+it+did+not+happen;Kernel+to+agent%3A+systems+thinking+all+the+way+down" alt="Typing animation" />
</p>

I build production LLM systems: multi-agent orchestration, retrieval-augmented generation, evaluation pipelines and LLM observability. My background in Linux internals, eBPF and Kubernetes shapes how I approach agent infrastructure, with the same attention to reliability, cost and failure handling that production systems demand.

## The Agent Control Room

This is how I think about every system I ship. An agent is not a prompt. It is a loop with tools, memory, guardrails, evaluation and a trace you can debug at 2am.

```mermaid
flowchart LR
    A[Perceive<br/>docs, logs, code, tickets] --> B[Plan<br/>planner and specialist agents]
    B --> C[Act<br/>MCP tools, APIs, sandboxed execution]
    C --> D[Evaluate<br/>rubrics, LLM-as-a-Judge, eval datasets]
    D --> E[Observe<br/>traces, cost, latency, failures]
    E -->|prompt and harness iteration| B
    D -->|below threshold| F[Human approval gate]
    F --> C
```

```text
$ agent run --task "score 4,000 hackathon prototypes before sunrise"

[planner]    decomposing task into architecture, security, scale, performance
[retrieval]  hybrid search over submissions, BM25 + embeddings, reranked
[council]    4 specialist agents scoring against a shared rubric
[judge]      faithfulness 0.94 | relevance 0.91 | recall 0.94
[guardrail]  tool boundaries enforced, sandbox on, human gate armed
[trace]      every token, tool call and retry logged in Langfuse
[cost]       per-evaluation cost down about 99% after pipeline redesign
[status]     shipped to production. demo is not a deployment.
```

> My rule: if an agent cannot show its trace, its eval scores and its failure mode, it is not ready for production. It is ready for a screenshot.

## Current roles

- **AI Engineer, Hack2skill.** I architect and operate a production multi-agent evaluation system, a council of specialist agents for architecture, scalability, security and performance, that scores hackathon prototypes at scale. Prompt and pipeline redesign cut the cost per evaluation by about 99%, and Langfuse tracing ties production traces back into prompt iteration.
- **Core maintainer, [jenkinsci/resources-ai-chatbot-plugin](https://github.com/jenkinsci/resources-ai-chatbot-plugin).** An LLM-powered RAG assistant for Jenkins covering chunking, embeddings, retrieval and grounded generation over documentation, logs and Git history, plus a self-healing build-failure agent that runs root-cause analysis over pipeline logs and proposes fixes.
- **Google Summer of Code Organization Admin, Jenkins.** I lead mentor and contributor onboarding and hosted the Jenkins GSoC 2027 mentors kickoff.
- **Technical Oversight Committee member, Continuous Delivery Foundation.** Elected by the CDF Governing Board, contributing to vendor-neutral guidance on agentic workloads in CI/CD, including agent harness design, sandboxing, tool boundaries and human-in-the-loop approval gates.
- **Content committee member, VMUG Connect**, reviewing conference proposals.
- **Mentor, Polaris School of Technology**, mentoring students on open source and Google Summer of Code.

## Selected work

- **Council of agents for hackathon evaluation.** Specialist agents with rubric-linked scoring, auditable outputs and eval-driven prompt iteration, running in production at Hack2skill.
- **Domain-aligned support triage.** Indexed 48 Excel workbooks and 203,943 evaluation rows into SQLite, aligned and deployed a Llama-3.2-3B model on the Nugen platform, and built a three-agent council with an LLM-as-a-Judge rubric that scored 5.0 out of 5 in live evaluation. The aligned model beat its unaligned base on answer relevance and correctness.
- **Jenkins RAG assistant and self-healing agent.** Retrieval over docs, logs and Git history for CI/CD troubleshooting, integrated into live Jenkins pipelines with tool calling, retries and end-to-end failure handling.
- **eBPF Defender.** A network security tool in Go and eBPF processing 1M daily TCP packets, cutting latency by 25% through efficient packet handling.

## Speaking

I speak regularly on agentic AI, eBPF, Kubernetes and open source, including Open Source Summit Japan, KubeCon Japan, AI_Dev Summit Europe, FOSSASIA, UbuCon Asia and CNCF community events. I hold The Linux Foundation badge for speaking at OSS Japan, ALS and ELC Asia 2026.

- [What Does eBPF Actually Cost?](https://www.youtube.com/watch?v=cRfh1TyfwUc), Open Source Summit Japan 2026, Tokyo
- [Reverse Engineering Using LLMs](https://youtu.be/w61lyzqhz7A), Linux Foundation
- [Linux Security with eBPF on Ubuntu](https://youtu.be/B5aM3WP1hNw), UbuCon Asia 2025
- [FOSSASIA 2026, Bangkok](https://www.youtube.com/live/4dzzzfORqIk)
- [Getting a Head Start in Your Career with Kubernetes](https://youtu.be/rq5U0qOAMYc), CNCF Bangalore

## Technical focus

- **Agentic systems:** multi-agent orchestration, agent harness design, tool and function calling, Model Context Protocol (MCP), context engineering, memory, retries and failure handling
- **LLM engineering:** structured outputs, prompt versioning, model routing, caching, streaming, cost and latency optimization, fine-tuning with LoRA and QLoRA
- **RAG and retrieval:** chunking strategies, embeddings, FAISS, Pinecone, Chroma, pgvector and Qdrant, hybrid search with BM25, reranking, grounded generation
- **Evaluation and observability:** rubric-based scoring, LLM-as-a-Judge, eval datasets, prompt regression testing, Langfuse, LangSmith, OpenTelemetry, Ragas
- **Backend and infrastructure:** Python, Go, FastAPI, Docker, Kubernetes, Helm, Jenkins, GitHub Actions, PostgreSQL, Redis, AWS, GCP, Linux internals, eBPF, Prometheus, Grafana

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,go,fastapi,docker,kubernetes,jenkins,postgres,redis,aws,gcp,linux,git,githubactions,prometheus,grafana" alt="Tech stack icons" />
</p>

## Education

B.Tech in Computer Science and Engineering (Data Science), Presidency University.

## Recognition

- Continuous Delivery Foundation Ambassador, 2024 to 2026, and Award Officer, 2024
- Program committees: eBPF Summit 2024, cdCon Japan 2023
- Dan Kohn Scholarship, three-time recipient
- AngelHack Coding Challenge, hat-trick winner

## Open to

Conference speaking, mentoring and teaching sessions on agentic AI and open source, and freelance AI engineering projects. The fastest way to reach me is [email](mailto:cnu1812@gmail.com) or [LinkedIn](https://www.linkedin.com/in/v-sreenivas-985088203).

## Signal

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=cnu1812&show_icons=true&theme=tokyonight&hide=stars&hide_border=true" height="165" alt="GitHub stats" />
  <img src="https://streak-stats.demolab.com?user=cnu1812&theme=tokyonight&hide_border=true" height="165" alt="GitHub streak" />
</p>

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=cnu1812&layout=compact&theme=tokyonight&hide_border=true" alt="Top languages" />
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=cnu1812&style=flat-square&color=7aa2f7&label=profile+views" alt="Profile views" />
</p>

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&height=110&section=footer" width="100%" alt="Footer wave" />
