<img src="./assets/skyline.svg" width="100%" alt="Vutukuri Sreenivas · AI engineer · @cnu1812. A train crosses a skyline drawn from 689 CPU samples." />

<p align="center">
  <a href="https://www.linkedin.com/in/v-sreenivas-985088203">LinkedIn</a> &nbsp;·&nbsp;
  <a href="#talks-and-open-source">Talks</a> &nbsp;·&nbsp;
  <a href="https://dev.to/cnu1812">Writing</a> &nbsp;·&nbsp;
  <a href="https://x.com/cnu1812">X</a> &nbsp;·&nbsp;
  <a href="mailto:cnu1812@gmail.com">Email</a>
</p>

<details>
<summary><strong>Every lit window in the skyline is a CPU sample.</strong> See how I drew it.</summary>

I profiled a Python app with [eBPF](https://github.com/cnu1812/eBPF) and turned the capture into a city. Each distinct call stack gets a building. Each time the profiler saw that stack, I lit another window.

That’s **104 buildings and 689 windows**. The tallest tower, just left of the sun, comes from [line 104 of the capture](https://github.com/cnu1812/eBPF/blob/1fd689921958e6aeea6cd1bdfe6b6f5774238fd9/final.folded#L104). Its stack appeared 41 times. I chose where the buildings sit, so the horizontal axis has no time scale.

To check the artwork, save [the capture](https://github.com/cnu1812/eBPF/blob/1fd689921958e6aeea6cd1bdfe6b6f5774238fd9/final.folded) as `final.folded` in a clone of [this repo](https://github.com/cnu1812/cnu1812) and run the [renderer](./lab/skyline.py).

```sh
python3 lab/skyline.py final.folded --check
```

</details>

**I build AI systems that evaluate software. Then I build tests to catch their mistakes.**

I designed and now run a multi-agent system that reviews hackathon prototypes. Four agents score architecture, scalability, security and performance against a shared rubric. If a score looks off, I can trace it back to the prompt and response in Langfuse. Redesigning the pipeline and prompts cut **cost per evaluation by about 99%**.

I’m a core maintainer of the [Jenkins AI chatbot](https://github.com/jenkinsci/resources-ai-chatbot-plugin), a retrieval-augmented assistant for CI/CD. When a build fails, the plugin [finds the relevant log lines](https://github.com/jenkinsci/resources-ai-chatbot-plugin/blob/db69637fc576bc0ceadbbc428a0ca7b8777467b7/chatbot-core/api/tools/log_parser.py#L33), [masks common secrets](https://github.com/jenkinsci/resources-ai-chatbot-plugin/blob/db69637fc576bc0ceadbbc428a0ca7b8777467b7/chatbot-core/api/tools/sanitizer.py#L219) and lets the developer [edit the excerpt](https://github.com/jenkinsci/resources-ai-chatbot-plugin/blob/db69637fc576bc0ceadbbc428a0ca7b8777467b7/docs/chatbot-core/diagnosis-agent.md) before it reaches the model. We [test the answers](https://github.com/jenkinsci/resources-ai-chatbot-plugin/blob/db69637fc576bc0ceadbbc428a0ca7b8777467b7/docs/chatbot-core/eval/llm-as-a-judge.md) against a fixed set of Jenkins questions.

## Projects

<p align="center">
  <a href="https://github.com/cnu1812/ITS/blob/main/app.py"><img src="./assets/search.svg" width="32%" alt="Search Lab · Compare four retrieval metrics" /></a>
  <a href="https://github.com/cnu1812/A2UI"><img src="./assets/nomad.svg" width="32%" alt="Nomad · Generate a travel checklist from a JSON layout" /></a>
  <a href="https://github.com/cnu1812/eBPF"><img src="./assets/profiler.svg" width="32%" alt="Profiler · Turn Python CPU samples into flame graphs with eBPF" /></a>
</p>

- **Search Lab** compares four ways to rank results. One case pairs “Jaguar speed specs” with a passage about a cat.
- **Nomad** turns a destination into a packing checklist. [Llama describes the interface in JSON](https://github.com/cnu1812/A2UI/blob/main/server.py) and the [browser renders it](https://github.com/cnu1812/A2UI/blob/main/index.html).
- **Profiler** [samples Python stacks at 99 Hz](https://github.com/cnu1812/eBPF/blob/master/realtime.sh) and draws flame graphs without changing the application.

<details>
<summary><strong>More engineering work and tools</strong></summary>

- **Support triage.** I indexed 203,943 evaluation rows from 48 workbooks in SQLite, aligned a Llama 3.2 3B model on Nugen and compared it with the base model using a three-agent review pipeline.
- **eBPF Defender.** I built a network security tool in Go and eBPF that processed a million TCP packets a day.
- **LLMs and retrieval (RAG).** I work with tool calling, MCP, structured outputs, LoRA, QLoRA, BM25, FAISS, pgvector and reranking.
- **Evaluation and operations.** I use regression datasets, LLM judges, Langfuse, Ragas, OpenTelemetry, Prometheus and Grafana.
- **Deployment.** Python, Go, FastAPI, PostgreSQL, Redis, Docker, Kubernetes, Helm, Jenkins, GitHub Actions, AWS and GCP.

</details>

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

## Talks and open source

I’m a **Google Summer of Code organization administrator for Jenkins** and a member of the **Continuous Delivery Foundation Technical Oversight Committee**.

<a href="https://www.youtube.com/watch?v=cRfh1TyfwUc"><img src="./assets/tokyo.svg" width="100%" alt="Watch What Does eBPF Actually Cost? · Open Source Summit Japan 2026" /></a>

<a href="https://www.youtube.com/watch?v=aTSpykomY6I"><img src="./assets/bangkok.svg" width="100%" alt="Watch Edge AI Security: Protecting Tiny Models on Tiny Machines · FOSSASIA Summit 2026 · Bangkok" /></a>

<a href="https://youtu.be/w61lyzqhz7A"><img src="./assets/amsterdam.svg" width="100%" alt="Watch Reverse Engineering Using LLMs · AI_dev Europe 2025 · Amsterdam" /></a>

<a href="https://youtu.be/B5aM3WP1hNw"><img src="./assets/kathmandu.svg" width="100%" alt="Watch Linux Security with eBPF on Ubuntu · UbuCon Asia 2025 · Kathmandu" /></a>

<a href="https://youtu.be/rq5U0qOAMYc"><img src="./assets/bengaluru.svg" width="100%" alt="Watch Getting a Head Start in Your Career with Kubernetes · CNCF Bangalore" /></a>

<details>
<summary><strong>Community work, recognition and event archive</strong></summary>

- Mentor at Jenkins GSoC
- CDF Ambassador (2024–2026) and Awards Officer (2024)
- Program and content committees at VMUG Connect, eBPF Summit 2024 and cdCon Japan 2023
- Three-time Dan Kohn Scholarship recipient and three-time AngelHack Coding Challenge winner
- B.Tech in Computer Science and Engineering (Data Science), Presidency University
- [FOSSASIA Summit 2026 livestream](https://www.youtube.com/live/4dzzzfORqIk) · Bangkok

</details>

---

I’m open to freelance AI engineering, conference talks and mentoring. [Get in touch](mailto:cnu1812@gmail.com).
