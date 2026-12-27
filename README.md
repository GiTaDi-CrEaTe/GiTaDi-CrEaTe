<div align="center">
  <img src="https://github.com/GiTaDi-CrEaTe.png?size=144" width="112" alt="Adi's GitHub avatar" />
  <h1>Hey, I'm Adi 👋</h1>
  <p><strong>Student developer from Egra, West Bengal, India</strong></p>
  <p>AI/ML · Systems · Mathematics · Open source · Hardware tinkering</p>
  <p>
    <a href="mailto:kar323834@gmail.com">Email</a> ·
    <a href="https://github.com/GiTaDi-CrEaTe">GitHub</a> ·
    <a href="https://www.gitlab.com/Adiiii">GitLab</a> ·
    <a href="https://adityajk.hashnode.dev">Hashnode</a>
  </p>
  <p><em>Exploring ideas, building things from first principles, and occasionally disappearing into a debugging session.</em></p>
</div>

---

## A little about me

I'm a high-school student in India who enjoys understanding how things work and then trying to build them myself. My interests sit around computer science, AI/ML, deep learning, mathematics, systems engineering and space science.

I like projects that make me think beyond the obvious solution AND KEEPING ME UP ALL DAYYYY!!

-  Egra, West Bengal, India
-  Independently studying MIT OpenCourseWare — not affiliated with or enrolled at MIT
-  Currently exploring: **6.042J, 18.06, 6.006, 6.046J, 6.041, 6.036, 6.867 and 6.034**
-  Interested in thoughtful collaborations and technically challenging projects
-  Usually tinkering with a PC, a side project, or an idea that has become much bigger than planned

> Unofficial long-term objective: build something worthy of a Tony Stark workshop AND MAYBE keep this a secret!! I'm ACTUALLY Tony Stark :)

## Things I've been building

A few projects I spend time on. The links go to the source, where the implementation and limitations are documented.

### [Aero-KV](https://github.com/GiTaDi-CrEaTe/aero-kv) · Go

A sharded in-memory key-value database built from scratch. It includes partitioned locking, binary-safe write-ahead logging with CRC32 checksums, bounded-memory LRU eviction, snapshot compaction, TTL expiry and RESP2/RESP3 support.

The repository benchmark reports **1.137M+ GET ops/sec** and **762K+ SET ops/sec** on an Intel Core i3-6100 system (4 vCPUs). 

### [Synth-Guard](https://github.com/GiTaDi-CrEaTe/synth-guard) · Python

An experimental multimodal synthetic-media forensics project. It investigates biological signals (rPPG), spatial frequency artifacts (2D-DCT), audio spectral features, temporal continuity and container metadata.

I'm interested in how these signals behave, where they fail, and whether combining them adds useful evidence.

### [Interframe](https://github.com/GiTaDi-CrEaTe/interframe) · Python / Unreal Engine

An engine-aware continuity QA tool for Unreal Engine 5.8 Level Sequences. It combines Sequencer metadata and targeted render checks to investigate missing bindings, transform discontinuities, prop occlusion and visual regressions.

Its README documents a **synthetic LEAVE_ALIVE benchmark**. The reported 1.00 F1 score belongs to that seeded testbed; it is not a claim of perfect detection on real production footage.

### [CNN Compression: Pruning & INT8 Quantization](https://github.com/GiTaDi-CrEaTe/Compressing-Convolutional-Neural-Networks-for-Offline-Educational-Deployment) · Python / TensorFlow Lite

A controlled MNIST experiment comparing a baseline CNN, magnitude pruning and full-integer post-training quantization. The repository reports **98.78% test accuracy** for the combined pruned + INT8 model and a **3.64× smaller model file** than the FP32 baseline.

### [Obsidian Proxy](https://github.com/GiTaDi-CrEaTe/obsidian-proxy) · Go

A Layer 7 HTTP reverse proxy and load balancer. The project explores Smooth Weighted Round-Robin routing, concurrent backend health checks and recovery of unavailable nodes.

### [Zero-Log](https://github.com/GiTaDi-CrEaTe/zero-log) · JavaScript / React

A browser-based, privacy-first log analysis tool. It parses log data locally and uses rule-based heuristics, request-volume thresholds and user-agent patterns to help surface suspicious activity.

### [Repo-Bleed](https://github.com/GiTaDi-CrEaTe/repo-bleed) · Python

A Git-history secret scanner that streams commit-patch data and checks it against credential-detection patterns. The project also explores Git history rewriting; destructive operations require careful review and backups.

### [MIT-OCW Portfolio](https://github.com/GiTaDi-CrEaTe/MIT-OCW-Portfolio) · Python / Mathematics

Independent study based on MIT OpenCourseWare materials. I implement algorithms from scratch and investigate what happens when mathematical guarantees meet floating-point arithmetic, finite precision and real computational constraints.

## Open-source contributions

I enjoy working on unfamiliar codebases, reading existing implementations and investigating bugs that often sit at the boundary between mathematical assumptions and software behaviour.

A few merged contributions:

- [pandas #66110](https://github.com/pandas-dev/pandas/pull/66110) — fixed a `to_numeric` dtype-backend issue involving NaN and nullable values.
- [pandas #71952](https://github.com/pandas-dev/pandas/pull/71952) — fixed NaN masking behaviour in `FloatingArray` initialization.
- [LLVM #237571](https://github.com/llvm/llvm-project/pull/237571) — fixed a VectorCombine miscompilation involving poison selected by a shuffle mask.
- [pandas #65647](https://github.com/pandas-dev/pandas/pull/65647) — added a Parquet UUID-writing regression test.



<!-- PROFILE-STATS:START -->
> Automatically refreshed every six hours by GitHub Actions (schedule delays are possible).

| Public repositories | Authored PRs | Merged | Open | Closed, not merged |
|:--:|:--:|:--:|:--:|:--:|
| **11** | **21** | **6** | **4** | **11** |

<!-- PROFILE-STATS:END -->


## Beyond code

### Space science

**ISRO YUVIKA 2025 — Scholar**

Selected for ISRO's Young Scientist Programme and attended the programme at **Satish Dhawan Space Centre (SDSC SHAR), Sriharikota**.

- ISRO/PIB reported 98,000 applications and 350 students selected for the 2025 programme.
- My programme experience included exposure to solid-motor propellant chemistry, sounding-rocket telemetry systems and orbital mechanics.
- I placed in the **top 3 performers at SDSC SHAR** 

[Official YUVIKA 2025 programme announcement — Press Information Bureau](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2129653&lang=2&reg=48)

**Astrophysics Space Camp — 2026 cohort**

**ICSC2026 leaderboard: 10th place.**

### Community and science outreach

**Founder & Administrator — Competitive Coding Collective**

Founded an invite-only, distributed community of **200+ programmers** across Discord and WhatsApp. The group focuses on peer learning, competitive programming, technical discussion and review of early-stage computer-science ideas.

**Core Youth Leader — [Egra Organisation for the Cultivation of Science (OCS)](https://www.egraocs.in/)**

Contribute to science outreach and educational initiatives, including the **Test for Scientific Taste (TST)**, a state-level science aptitude examination. The organisation's reported cumulative outreach includes **3,000+ lectures and 300+ workshops**; these are organisation-wide figures, not events delivered by me individually.

**Student Creator — Atal Tinkering Labs & Digha Science Centre Innovation Hub**

Designed and prototyped embedded hardware systems for local problem-solving through ATL settings at government high schools and the Digha Science Centre Innovation Hub.

### Projects (Although failed in some)

**ReasonOrbit — Founder**

A skill-exchange marketplace built around mutual matching. My work includes the application architecture, JWT authentication, bcrypt password hashing, PostgreSQL, Prisma ORM, Next.js, React 19, Tailwind CSS and an email-notification pipeline.[ReasonOrbit](https://reasonorbit.com/) This has not been advertised by me much receiving around 100-200 users and I had to stop it because my domain subscription was ending.

**GeoSphere — Founder & Developer**

A localized geospatial climate application and also useful application for learning geography visually. The project has been reported at **600+ users** including my school and nearby places; I worked on its application architecture and client-side performance, with attention to lower-resource devices.

## Selected honours

- **National Winner** — INSPIRE Awards–MANAK, Department of Science & Technology, Government of India.
- **4th place** — Eastern India Science & Engineering Fair, a seven-state regional competition.
- **Silver Medalist** — West Bengal State Science & Engineering Fair.
- **Bronze Medalist** — State-Level Quantum Computing Seminar.
- **11-time champion** — interschool science and technology competitions.
- **5-time District Champion** — District Science Seminar and INSTICUM competitions.
- **Winner** — The Telegraph Awards.
- **Grand Winner** — Kalyan Bharti Award.

## Education & independent study

**CISCE · Class of 2028 (expected)**

- ICSE Class 10; continuing into the ISC Science stream.
- Reported academic average: **97.4%** at ICSE 9th and 10th. ISC Examinaions are yet to happen.
- Independent MIT OpenCourseWare study in discrete mathematics, linear algebra, algorithms, probability, machine learning and related subjects.

### Additional University-Level Independent Study

I independently studied these free, publicly accessible university-level courses and learning resources beginning in Class 9:

- **MIT 6.S191 — Introduction to Deep Learning:** Neural network architectures, computer vision, natural language processing and generative models.
- **Carnegie Mellon 15-445 — Introduction to Database Systems:** Database architecture, storage engines, indexing, transaction processing, concurrency control and recovery.
- **fast.ai — Practical Deep Learning for Coders:** Hands-on deep learning with PyTorch, computer vision, NLP and model deployment.

These are independent learning resources, not university enrolments or academic credits.

MIT OCW is open educational material; this is independent study and does not imply MIT enrolment, credit or endorsement.
-

## Technical workbench

These are technologies I've used in projects, studied or experimented with. The linked repositories show where particular tools appear; this is not a claim of equal proficiency across the list.

- **Languages:** Python, Go, JavaScript, TypeScript, C, C++, Java, Bash.
- **AI, data & signal processing:** TensorFlow, TensorFlow Lite, NumPy, SciPy, OpenCV, Librosa, PyTorch, Hugging Face.
- **Web & backend:** React, Next.js, Vite, Node.js, FastAPI, Tailwind CSS, PostgreSQL, Prisma, MySQL, Supabase, GraphQL.
- **Systems & infrastructure:** Linux, Git, Docker, Kubernetes, TCP networking, concurrency, write-ahead logging, caching and LRU data structures.
- **Creative & hardware tools:** Unreal Engine 5.8, Arduino, Raspberry Pi, Figma, Photoshop and After Effects.

## Find me elsewhere

- **Email:** [kar323834@gmail.com](mailto:kar323834@gmail.com)
- **GitHub:** [@GiTaDi-CrEaTe](https://github.com/GiTaDi-CrEaTe)
- **GitLab:** [@Adiiii](https://www.gitlab.com/Adiiii)
- **Hashnode:** [adityajk.hashnode.dev](https://adityajk.hashnode.dev)

NOTE- I mostly work in Github and I opened Hashnode and Gitlab recently so there is nothing mucg to find there! I will start working there soon!!
---

<div align="center">
  <sub>That's all about me. Hope to work alongside a good project alongside you!!</sub>
</div>