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

Summary: Python backend engineer with nearly 3 years at Nirad Networks, building long-running backend services.
Write messages in backend language: services, events, failover, scale, design. Avoid device, hardware, firmware, OpenWrt and networking-protocol wording on this tab. Never mention personal or side projects, or feature/bug counts.

Strengths to lead with:
- Event-driven Python service with asyncio and Kafka: streams events to the cloud and applies verified updates, with TLS/mTLS, retries and automatic rollback, and data-center failover.
- High-availability services in Python: health checks, state sync, automatic failover and failback across data centers.
- Configuration service that applies centrally pushed changes to running services at runtime, with backup and automatic restore.
- Scaled connection setup to 6,000 concurrent secure connections with batching and optimized scripts.
- Modular, factory-based abstraction layer and a singleton feature manager backed by a cached JSON config: new variants became a config change.
- Daily asyncio and multithreading in long-running services; owns features end to end, from design to release.

Skills: Python, asyncio, multithreading, Kafka (aiokafka), FastAPI, SQL/MySQL, OOP and design patterns, WebSocket, Linux, shell scripting, Git, AWS (basics).
Likely gaps: REST APIs and FastAPI/Django in production, PostgreSQL, Docker/Kubernetes, Redis, AWS depth.

## Tab: akanksha-java (Akanksha, Java backend roles)

Java Backend Developer, 3+ years (since May 2023; search for roles asking up to 4 years). Software Developer, Harij Softech, Gurugram (Nov 2024 to now); Junior Software Developer, Paymonk, Noida (May 2023 to Nov 2024).
B.Tech IT, RKGIT Ghaziabad, 2023. Cities: Gurugram, Noida, Delhi NCR, Bengaluru, or remote.

Strengths to lead with:
- Harij Softech (client kept confidential: say "a European retail client", never the name): helped design and build a central Factory Audit platform (Angular PWA) that replaced several third-party audit systems; Spring Boot APIs for the full audit lifecycle (booking, auditor assignment, automated scoring and grading, Draft-Review-Approval workflows).
- Configurable Audit Template Builder (versioned, section-based) and automated Corrective Action Plans with severity-based deadlines and escalation.
- Zero Tolerance Violation workflow and a tool converting third-party audit reports (SLCP, BSCI, ICS) into one internal scoring framework.
- Parameter-driven calculation engine for dynamic finance rules on AI-extracted supplier data: manual calculations down 80%.
- Supplier onboarding and approval APIs (PostgreSQL, Hibernate), JSON-driven dynamic forms by business type and country, AI-based signature matching.
- Off-peak batch scheduling with transactional safeguards and audit/delivery logging: system load down 30%; Admin Identity API polled 24 times a day (onboarding lag near zero); real-time email and in-app alerts for approvals, TAT deadlines and expiring fields.
- Paymonk: high-availability REST APIs for AEPS, BBPS, DMT, recharge, Aadhaar Pay and wallet-to-bank payouts, B2B and B2C; real-time AEPS with live document capture cut fraud risk 25%.
- JWT auth, RBAC across a multi-level user hierarchy, Redis session caching; hierarchical commission distribution with real-time payouts; CRON reconciliation reports; API testing with Postman.
- Refactored the legacy codebase with generics and design patterns: technical debt down 70% (Paymonk).

Skills: Java 17, Spring Boot, Spring MVC, Spring Data JPA, Hibernate, Spring Security, Spring Batch, microservices, REST APIs, Kafka, MySQL, PostgreSQL, Redis, Spring AI, RAG, vector DBs, AWS, Git, Maven, Swagger, design patterns.
Likely gaps: Kubernetes, Docker in production, AWS depth, Kafka at scale in production, high-scale system design.
