# Profiles for the morning AI review

No contact details here on purpose: this repo is public.

## Tab: shreyash-networking (Shreyash, networking roles)

Software Engineer, Nirad Networks, Bengaluru, since Jan 2024 (about 3 years; search for roles asking up to 4 years). Never mention Benison Technologies.
B.Tech CSE, RKGIT Ghaziabad, 2023, GPA 8.0. Employee of the Quarter, Q1 2026, for the end-to-end IPsec SD-WAN feature.
Cities: Noida, Gurugram, Delhi NCR, Bengaluru, Pune, or remote.

Strengths to lead with:
- IPsec site-to-site VPN end-to-end on strongSwan (swanctl/VICI) for OpenWrt SD-WAN devices: dynamic tunnels, NAT-T, AEAD ciphers, MOBIKE, policy-based routing.
- BGP and BFD over IPsec with FRR; daemon tears down child SAs on BFD failure, failover under one second.
- HA: self-healing watchdogs, make-before-break tunnel switchover, DC-DR redundancy, automatic recovery of unreachable primary WANs.
- Hardware Abstraction Layer with modular handlers, threading and caching; singleton Feature Manager replacing checks across 20-30 scripts.
- 464XLAT for 4G/5G, mwan3 multi-WAN failover, Ethernet bonding, VLANs, QoS via LuCI; Wi-Fi as WAN on OpenWrt.
- Scaled IPsec tunnel setup to 6,000 tunnels: batched bring-up, dynamic interface creation via shell scripts, optimized startup/update scripts.
- Bring-up of 20+ hardware models on the device-management agent.

Skills: Python, Linux networking, TCP/IP, IPsec/strongSwan, BGP/BFD, FRR, OpenWrt, SD-WAN, Wi-Fi, Bash, Git, SQL.
Likely gaps: C/C++ for data-plane roles, CCNP-style enterprise networking, Ansible/NETCONF automation, Kubernetes networking.

## Tab: shreyash-backend (Shreyash, Python backend roles)

Summary: Software Engineer with nearly 3 years building backend services and system software in Python.

Strengths to lead with:
- Event-driven Python asyncio service using Kafka to stream security alerts to the cloud and apply verified rule updates, with TLS/mTLS, automatic rollback and data-center failover.
- HAL with modular handler architecture, threading and caching of stable attributes.
- Singleton Feature Manager backed by a cached JSON capability config; new device variants became a config change.
- HA in Python: health monitoring, status sync, automated primary/DR failover and failback across data centers.
- Configuration management service applying centrally pushed config at runtime, with backup and auto-restore.
- Scaled secure connection setup to 6,000 connections with batched bring-up and optimized scripts.
- End-to-end feature delivery from web UI to device services; 20+ hardware models; unit tests. (Don't mention feature or bug counts, or REST API work.)

Skills: Python, asyncio, multithreading, Kafka (aiokafka), FastAPI, SQL/MySQL, OOP and design patterns, WebSocket, Linux, shell scripting, Git, AWS (basics).
Likely gaps: REST APIs and FastAPI/Django in production, PostgreSQL, Docker/Kubernetes, Redis, AWS depth. Building a microservices monitoring platform (FastAPI, Kafka, MySQL).

## Tab: akanksha-java (Akanksha, Java backend roles)

Java Backend Developer, 3+ years (since May 2023; search for roles asking up to 4 years). Software Developer, Harij Softech, Gurugram (Nov 2024 to now); Junior Software Developer, Paymonk, Noida (May 2023 to Nov 2024).
B.Tech IT, RKGIT Ghaziabad, 2023. Cities: Gurugram, Noida, Delhi NCR, Bengaluru, or remote.

Strengths to lead with:
- Fintech payments APIs at Paymonk: AEPS, BBPS, DMT, recharge, Aadhaar Pay, wallet-to-bank payout, B2B and B2C; real-time AEPS with live document capture cut fraud risk 25%.
- JWT, RBAC across a multi-tier hierarchy, Redis session caching; hierarchical commission distribution; reconciliation reports.
- Kafka for asynchronous transaction-status updates and SMS/email notifications at Paymonk.
- Refactor with generics and design patterns cut technical debt 70% (at Paymonk).
- Factory audit and compliance platform: audit lifecycle APIs, versioned template builder, corrective action plans, Draft-Review-Approval workflows.
- Batch and notification engine with Spring Batch/scheduling, off-peak jobs cut system load 30%, real-time alerts reducing SLA breaches.
- Supplier platform: parameter-driven calculation engine cut manual calculations 80%; AI-extracted finance data and signature matching (Spring AI, RAG).

Skills: Java 17/11/8, Spring Boot, Spring MVC, Spring Data JPA, Hibernate, Spring Security, Spring Batch, microservices, REST, JWT, RBAC, MySQL, PostgreSQL, Redis, Kafka, Docker, GCP Cloud Storage, Maven, Git, HLD/LLD, design patterns.
Likely gaps: Kubernetes, AWS, Kafka at scale in production, system design at high scale.
