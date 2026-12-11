<p align="center">
  <a href="https://ashutosh-yadav-256.github.io/Ashutosh-Yadav-256/christmas.html">
    <img src="docs/crayon-winter-banner.svg" alt="Ashutosh Yadav · Animated crayon Christmas scene for winter 2026–2027" width="100%" />
  </a>
</p>

<p align="center">
  <a href="https://ashutoshwork.space"><img src="https://img.shields.io/badge/PORTFOLIO-ashutoshwork.space-0F172A?style=for-the-badge&amp;labelColor=090D16" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/ashutoshyadav256/"><img src="https://img.shields.io/badge/LINKEDIN-ashutoshyadav256-0F172A?style=for-the-badge&amp;labelColor=090D16" alt="LinkedIn" /></a>
  <a href="https://www.linkedin.com/company/cmplxity/"><img src="https://img.shields.io/badge/VENTURE-CMPLXITY-635BFF?style=for-the-badge&amp;labelColor=090D16" alt="Cmplxity" /></a>
  <a href="https://x.com/cmplxitydev"><img src="https://img.shields.io/badge/X-%40cmplxitydev-0F172A?style=for-the-badge&amp;labelColor=090D16" alt="Cmplxity on X" /></a>
</p>

## 01 / Executive profile

I’m a software engineer and founder based in **Delhi NCR, India**. I build developer infrastructure, compilers, distributed backends, and local-first tools. I’m drawn to the parts of software that explain why a system behaves the way it does, from how a compiler lowers code to how a service handles a surge in traffic.

I’m building **Cmplxity** to catch architecture problems early and am open to **Software Engineering** and **Associate Product Manager (APM)** roles.

| Background | Details |
| :--- | :--- |
| **Education** | B.Tech in Computer Science & Engineering · Amity University, Noida · 2022–Dec 2026 |
| **Research** | Co-authored *CarbonX: A Carbon-First Framework for Green and Energy-Efficient Large Language Model Inference* with Rishmita Tamuli and Juhi Singh. The paper proposes carbon-aware scheduling and routing for LLM inference and was accepted for PEIS 2026 (paper 902). [Conference program](https://www.scrs.in/conference/peis2026/page/PEIS_2026_Program_Schedule) · [Springer proceedings, vol. 4](https://link.springer.com/book/9783032344878) |
| **Rankings** | AIR 111 in Naukri Campus AINCAT ’26 · Top 1% globally on TryHackMe · 1,000+ data structures and algorithms problems solved |

## 02 / Experience & leadership

- **Founder, Cmplxity · 2026–present**<br />
  I built local checks to catch dependency cycles, module-boundary violations, and duplicate utilities before a pull request opens. Cmplxity uses Tarjan’s strongly connected components algorithm, Oxc AST parsing, and MinHash, with integrations for the CLI, MCP, and GitHub Actions. [Cmplxity case study](https://ashutoshwork.space/work/cmplxity)
- **Research Intern, Software Engineering · Open Health Systems Laboratory · May–Jul 2025**<br />
  Built Spring Boot REST and GraphQL services and asynchronous Kafka/PostgreSQL pipelines for **10,000+ DICOM records**. Applied TDD and BDD in Jenkins and Docker CI/CD, reducing escaped production defects by **30%** and mean time to recovery from **40 h to 24 h**. Fixed **five critical authentication vulnerabilities**.
- **President, IET Technical Club · Amity University · 2024–2025**<br />
  Led a **45-member** engineering club and organized **15+ workshops and hackathons**. Placed first in the *Amity IET Techno Talk Showdown* and *The Tycoons* entrepreneurial pitch competition.

## 03 / Flagship systems & benchmarks

| System | Implementation and results |
| :--- | :--- |
| [**RediForge**](https://github.com/Ashutosh-Yadav-256/RediForge) | Zero-dependency Node.js datastore with **102 RESP2 commands**, TTL/LRU eviction, RDB/AOF persistence, and **153 automated tests**. Measured **820K+ GET operations/s** in the repository microbenchmark. |
| [**ArchStandards**](https://github.com/Ashutosh-Yadav-256/ArchStandards) | Enforces **18 architecture rules** with deterministic TypeScript AST policies and reports results on pull requests through GitHub Checks. |
| [**Distributed Order Processing**](https://github.com/Ashutosh-Yadav-256/Distributed-order-processing-system) | Four Spring Boot services coordinate order workflows with RabbitMQ choreography, PostgreSQL isolation, Redis caching, and compensating transactions. Deploys to AWS EC2 and includes [Terraform for EKS](https://github.com/Ashutosh-Yadav-256/Distributed-order-processing-system/blob/main/infrastructure/terraform/eks.tf). |
| [**ANANTA OCR**](https://github.com/Ashutosh-Yadav-256/ANANTA_OCR) | Recovers layout and reading order across **22 scheduled Indian languages**. Combines **37-class RT-DETR** layout detection, a DeepSeek-V2 MoE decoder, and fused Triton sparse-attention kernels. |
| [**Amazon Sentiment Analysis Pipeline**](https://github.com/Ashutosh-Yadav-256/Amazon-Sentiment-Analysis-Pipeline) | Processes **10M+ reviews** with S3 and AWS Glue/PySpark. The fine-tuned DistilBERT classifier reached **93% F1** on the reported SageMaker evaluation. |
| [**VAANIX**](https://github.com/Ashutosh-Yadav-256/VAANIX) | End-to-end neural speech synthesis across **10 Indic languages and English**, using discrete audio codecs and a Vocos vocoder for **24 kHz** output. |
| [**CCompiler.site**](https://ccompiler.site/) | Native **x86-64 C compiler** written in pure C. The playground exposes tokenization, typed ASTs, three-address IR, code generation, and execution. |

### More from my engineering archive

- **FlowMesh** connects on-premise services to self-hosted workflows through outbound mTLS. NATS JetStream backs durable, replayable workflow execution. [Case study](https://ashutoshwork.space/work/flowmesh)
- **HermesDocs** is a local-first document editor. Yjs handles live collaboration, while ECDSA signatures and a Merkle DAG make revision history verifiable. [Case study](https://ashutoshwork.space/work/hermesdocs)
- **VaultSync** is an offline-first encrypted document vault for Android and iOS. It uses the platform keystore and keychain for key protection. [Case study](https://ashutoshwork.space/work/vaultsync)

## 04 / Technical stack & certifications

- **Languages** · C, Python, Java 11+, TypeScript, Go, SQL
- **Backend and distributed systems** · Spring Boot 3, Node.js, REST, GraphQL, Kafka, RabbitMQ, PostgreSQL, Redis
- **AI/ML and systems** · PyTorch, Hugging Face Transformers, Triton, CUDA, x86-64 assembly, Linux
- **Local-first and mobile** · Yjs, IndexedDB, WebRTC, Kotlin, Swift
- **Cloud and delivery** · AWS EC2, EKS, S3, Glue and SageMaker, Cloudflare Workers, Docker, Kubernetes, Terraform, GitHub Actions

<details>
<summary><strong>Certifications &amp; simulations</strong></summary>

- **Google** · AI Professional Certificate (8 courses), Project Management Professional Certificate (7 courses), AI Essentials (5 courses)
- **Cloud and infrastructure** · AWS Academy Cloud Foundations, NPTEL Cloud Computing
- **Industry simulation** · Forage Y Combinator Software Engineer Job Simulation, covering a Kanban drag-and-drop workflow, a Node.js REST API, and SQL daily-active-user analytics

[Portfolio credentials](https://ashutoshwork.space/credentials)

</details>

## 05 / Winter contribution trail · 2026 → 2027

<p align="center">
  <a href="https://github.com/Ashutosh-Yadav-256#js-contribution-activity-description">
    <img src="assets/winter-live/winter-calendar-25021da0cd63.svg" alt="Winter contribution calendar and GitHub activity milestones from 10K to 50K" width="100%" />
  </a>
</p>
