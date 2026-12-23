<img src="./assets/stack.svg" width="100%" alt="Vutukuri Sreenivas · AI Engineer and open source maintainer. Four agents exchange signals above a retrieval index and a runtime layer." />

<p align="center">
  <a href="https://www.linkedin.com/in/v-sreenivas-985088203">LinkedIn</a> &nbsp;·&nbsp;
  <a href="https://dev.to/cnu1812">Writing</a> &nbsp;·&nbsp;
  <a href="#talks-and-open-source">Talks</a> &nbsp;·&nbsp;
  <a href="https://x.com/cnu1812">X</a> &nbsp;·&nbsp;
  <a href="mailto:cnu1812@gmail.com">Email</a>
</p>

**I build AI systems that evaluate software. Then I build tests to catch their mistakes.**

At **Hack2skill**, I designed and now run a multi-agent system that reviews hackathon prototypes. Four agents score architecture, scalability, security and performance against a shared rubric. When a score looks off, I use Langfuse to inspect the prompt and response. Redesigning the prompts and pipeline cut **cost per evaluation by about 99%**.

I’m a core maintainer of the [Jenkins AI chatbot](https://github.com/jenkinsci/resources-ai-chatbot-plugin), a retrieval-augmented assistant for CI/CD. When a build fails, the plugin [finds the relevant log lines](https://github.com/jenkinsci/resources-ai-chatbot-plugin/blob/db69637fc576bc0ceadbbc428a0ca7b8777467b7/chatbot-core/api/tools/log_parser.py#L33), [masks common secrets](https://github.com/jenkinsci/resources-ai-chatbot-plugin/blob/db69637fc576bc0ceadbbc428a0ca7b8777467b7/chatbot-core/api/tools/sanitizer.py#L219) and lets the developer [edit the excerpt](https://github.com/jenkinsci/resources-ai-chatbot-plugin/blob/db69637fc576bc0ceadbbc428a0ca7b8777467b7/docs/chatbot-core/diagnosis-agent.md) before it reaches the model. We [test the answers](https://github.com/jenkinsci/resources-ai-chatbot-plugin/blob/db69637fc576bc0ceadbbc428a0ca7b8777467b7/docs/chatbot-core/eval/llm-as-a-judge.md) against a fixed set of Jenkins questions.

## Can you beat the retriever?

An alert reads **“Checkout API returns HTTP 503 after deploy.”** A retriever ranks two runbooks by the cosine similarity of their word counts. Which change would you ship?

<img src="./assets/retrieval.svg" width="100%" alt="Cosine similarity of word counts. First, Checkout API returns HTTP 502 after deploy, scores 0.857. Second, HTTP 503 · Checkout service unavailable, scores 0.507." />

<details>
<summary><strong>A · Raise the minimum score to 0.80</strong></summary>

That keeps the wrong runbook. The first title matches six of the seven tokens, but it describes a `502`. The cutoff removes the only result about `503`.

</details>

<details>
<summary><strong>B · Filter by HTTP status before ranking</strong></summary>

**This passes the test.** The alert already carries the HTTP status as a separate field. Filtering on that field leaves only the `503` runbook.

Now change the alert to `504`. Neither runbook qualifies, so the system asks for more evidence. I keep both cases as regression tests.

</details>

[Python code and tests](./lab/retrieval.py) · Runs locally with Python 3.9+ and no API key.

## Selected projects

| Project | What I built |
| --- | --- |
| [Search lab](https://github.com/cnu1812/ITS/blob/main/app.py) | A Streamlit app that compares four search metrics. Try a negated sentence, a mismatched error code or “Jaguar” as a car versus an animal. |
| [Nomad](https://github.com/cnu1812/A2UI) | A travel assistant that turns a destination into a packing checklist. [Llama returns a JSON layout](https://github.com/cnu1812/A2UI/blob/main/server.py) and the [browser renders it](https://github.com/cnu1812/A2UI/blob/main/index.html). |
| [Python profiler](https://github.com/cnu1812/eBPF) | An [eBPF sampler running at 99 Hz](https://github.com/cnu1812/eBPF/blob/master/realtime.sh) that turns stack samples into flame graphs without changing application code. |

<details>
<summary><strong>More engineering work and tools</strong></summary>

- **Support triage.** I indexed 203,943 evaluation rows from 48 workbooks in SQLite, aligned a Llama 3.2 3B model on Nugen and compared it with the base model using a three-agent review pipeline.
- **eBPF Defender.** I built a network security tool in Go and eBPF that processed a million TCP packets a day.
- **LLMs and retrieval (RAG).** I work with tool calling, MCP, structured outputs, LoRA, QLoRA, BM25, FAISS, pgvector and reranking.
- **Evaluation and operations.** I use regression datasets, LLM judges, Langfuse, Ragas, OpenTelemetry, Prometheus and Grafana.
- **Deployment.** Python, Go, FastAPI, PostgreSQL, Redis, Docker, Kubernetes, Helm, Jenkins, GitHub Actions, AWS and GCP.

</details>

## Talks and open source

I’m a **Google Summer of Code organization administrator for Jenkins** and a member of the **Continuous Delivery Foundation Technical Oversight Committee**.

- [What Does eBPF Actually Cost?](https://www.youtube.com/watch?v=cRfh1TyfwUc) · Open Source Summit Japan 2026
- [Reverse Engineering Using LLMs](https://youtu.be/w61lyzqhz7A) · AI_dev Europe 2025
- [Linux Security with eBPF on Ubuntu](https://youtu.be/B5aM3WP1hNw) · UbuCon Asia 2025

<details>
<summary><strong>More talks, community work and recognition</strong></summary>

- [FOSSASIA Summit 2026](https://www.youtube.com/live/4dzzzfORqIk) · Bangkok
- [Getting a Head Start in Your Career with Kubernetes](https://youtu.be/rq5U0qOAMYc) · CNCF Bangalore
- Mentor at Jenkins GSoC and Polaris School of Technology
- CDF Ambassador (2024–2026) and Awards Officer (2024)
- Program and content committees at VMUG Connect, eBPF Summit 2024 and cdCon Japan 2023
- Three-time Dan Kohn Scholarship recipient and three-time AngelHack Coding Challenge winner
- B.Tech in Computer Science and Engineering (Data Science), Presidency University

</details>

---

I’m open to freelance AI engineering, conference talks and mentoring. [Get in touch](mailto:cnu1812@gmail.com).
