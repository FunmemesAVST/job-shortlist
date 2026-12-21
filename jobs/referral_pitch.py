"""Add a job-specific "pitch" to scored.json for jobs rated Apply or Maybe (all sources).

The pitch is the middle paragraph of the referral / recruiter email on the site.
It only uses facts from jobs/profiles.md: an intro line plus the two achievements
whose keywords best match the job's title and description.

Run from the repo root:  python3 jobs/referral_pitch.py
Existing pitches are kept unless you pass --redo.
"""
import json, re, sys

INTRO = {
    "shreyash-networking": "I'm a Python engineer with nearly 3 years at Nirad Networks building SD-WAN device software on OpenWrt.",
    "shreyash-backend": "I'm a Python backend engineer with nearly 3 years at Nirad Networks, building long-running backend services.",
    "akanksha-java": "I'm a Java backend developer with 3+ years building Spring Boot microservices.",
}

# (fact, keywords, base priority). Facts come from jobs/profiles.md only.
SHREYASH = [
    ("I delivered our end-to-end IPsec site-to-site VPN feature on strongSwan, which earned me Employee of the Quarter (Q1 2026).",
     ["ipsec", "vpn", "sd-wan", "sdwan", "encrypt", "tunnel", "firewall", "network security", "zero trust", "sase"], 3),
    ("I built BGP and BFD over IPsec with FRR, with failover in under a second.",
     ["bgp", "bfd", "routing", "l3", "frr", "ospf", "protocol", "router"], 2.5),
    ("I built high-availability services in Python: health monitoring and automated primary/DR failover and failback across data centers.",
     ["availability", "reliab", "sre", "failover", "infrastructure", "infra", "distributed", "resilien", "production", "uptime", "platform"], 2),
    ("I built an event-driven asyncio service on Kafka that streams security alerts to the cloud, with TLS/mTLS and automatic rollback.",
     ["kafka", "event", "stream", "async", "message", "queue", "real-time", "realtime", "cloud", "microservice", "pub/sub"], 2.2),
    ("I built a configuration management service that applies centrally pushed config at runtime, with backup and auto-restore.",
     ["automation", "configuration", "config", "ansible", "devops", "deploy", "netconf", "orchestrat", "provisioning"], 1.5),
    ("I scaled our secure tunnel setup to 6,000 tunnels by bringing them up in batches and optimizing the startup scripts.",
     ["scale", "scalab", "performance", "throughput", "batch", "high volume", "large-scale", "optimi", "linux", "systems", "concurren"], 1.5),
    ("I designed a Python Hardware Abstraction Layer with modular handlers, threading and caching, used across 20+ hardware models.",
     ["design pattern", "architect", "oop", "object-oriented", "hardware", "embedded", "device", "multithread", "thread", "system software", "firmware"], 1.4),
    ("I've worked on multi-WAN failover, 4G/5G (464XLAT), VLANs, bonding and QoS on OpenWrt.",
     ["wan", "5g", "4g", "lte", "telecom", "vlan", "qos", "switching", "l2", "ethernet", "openwrt", "wireless", "wi-fi", "wifi"], 1.3),
    ("I own features end to end, from the web UI to the device services, and have brought up 20+ hardware models.",
     ["backend", "api", "rest", "saas", "product", "web", "django", "fastapi", "flask", "full stack", "end-to-end", "end to end"], 1.6),
]
AKANKSHA = [
    ("At Paymonk I built high-availability payment APIs (AEPS, BBPS, DMT, payouts) for B2B and B2C users, including real-time AEPS with live document capture that cut fraud risk by 25%.",
     ["payment", "fintech", "bank", "financ", "upi", "transaction", "wallet", "lending", "loan", "billing", "trade", "trading", "market", "insurance", "credit", "risk"], 3),
    ("At Harij Softech I help build a central audit and compliance platform for a European retail client, with Spring Boot APIs for the full audit lifecycle, automated scoring and Draft-Review-Approval workflows.",
     ["microservice", "workflow", "enterprise", "compliance", "saas", "platform", "spring boot", "springboot", "rest", "audit", "retail", "supply"], 2.6),
    ("I built supplier onboarding and approval APIs on PostgreSQL and Hibernate, with JSON-driven dynamic forms by business type and country.",
     ["postgres", "hibernate", "jpa", "onboarding", "form", "database", "sql", "crud", "api"], 1.7),
    ("I implemented JWT auth and RBAC across a multi-level user hierarchy, with Redis session caching.",
     ["security", "auth", "jwt", "redis", "cach", "oauth", "identity", "access", "spring security"], 1.8),
    ("I scheduled heavy batch jobs off-peak with transactional safeguards and audit logging, cutting system load by 30%.",
     ["batch", "schedul", "data", "etl", "performance", "scale", "scalab", "throughput", "job"], 1.6),
    ("My parameter-driven calculation engine for finance rules cut manual calculations by 80%.",
     ["supply chain", "analytics", "calculation", "pricing", "rules engine", "rule engine", "automation", "finance"], 1.2),
    ("I've used Spring AI with RAG to process AI-extracted supplier data and match signatures.",
     ["ai", "genai", "llm", "rag", "machine learning", " ml ", "agent"], 1.0),
    ("A refactor I led with generics and design patterns cut our technical debt by 70%.",
     ["design pattern", "clean code", "code quality", "lld", "oop", "refactor", "best practice", "senior"], 1.2),
    ("I built real-time email and in-app alerts for approvals and deadlines, and hierarchical commission payouts in real time.",
     ["notification", "alert", "real-time", "realtime", "event", "kafka", "messag"], 1.0),
]
# Backend tab: same work, written in backend terms (no device / hardware wording).
SHREYASH_BACKEND = [
    ("I built an event-driven Python service with asyncio and Kafka that streams events to the cloud and applies verified updates, with TLS/mTLS, retries and automatic rollback.",
     ["kafka", "event", "stream", "async", "message", "queue", "real-time", "realtime", "cloud", "microservice", "pub/sub", "backend"], 3),
    ("I built high-availability services in Python, with health checks, state sync and automatic failover and failback across data centers.",
     ["availability", "reliab", "sre", "failover", "infrastructure", "distributed", "resilien", "production", "uptime", "platform", "scal"], 2.4),
    ("I built a configuration service that applies centrally pushed changes to running services at runtime, with backup and automatic restore when an update fails.",
     ["configuration", "config", "automation", "devops", "deploy", "orchestrat", "platform", "service"], 1.6),
    ("I scaled connection setup to 6,000 concurrent secure connections by batching the work and optimizing the startup scripts.",
     ["scale", "scalab", "performance", "throughput", "batch", "high volume", "large-scale", "optimi", "concurren", "linux"], 1.8),
    ("I designed a modular, factory-based abstraction layer and a singleton feature manager with a cached JSON config, so adding new variants became a config change instead of code.",
     ["design pattern", "architect", "oop", "object-oriented", "clean code", "lld", "maintainab", "refactor", "solid"], 1.7),
    ("I work with asyncio and multithreading every day in long-running Python services.",
     ["multithread", "thread", "concurren", "async", "parallel", "gil", "multiprocess"], 1.3),
    ("I own features end to end, from design and code to testing and release.",
     ["end-to-end", "end to end", "ownership", "product", "full stack", "deliver", "agile"], 1.0),
]
FACTS = {"shreyash-networking": SHREYASH, "shreyash-backend": SHREYASH_BACKEND, "akanksha-java": AKANKSHA}


def hits(text, kws):
    # match at word starts, so "ai" doesn't hit "maintain" and "financ" hits "finance"/"financial"
    return sum(len(re.findall(r"(?<![a-z0-9])" + re.escape(k.strip()), text)) for k in kws)


BASE = {t["id"]: t.get("base_tab", t["id"]) for t in json.load(open("jobs/config.json"))["tabs"]}


def pitch_for(job):
    tab = BASE.get(job["tab"], job["tab"])
    title = (job.get("title") or "").lower()
    text = " ".join([job.get("title") or "", job.get("description") or "", job.get("skills") or ""]).lower()
    ai_kw = r"\b(ai|genai|llm|rag|ml)\b"
    scored = []
    for i, (fact, kws, base) in enumerate(FACTS[tab]):
        if "Spring AI" in fact and not (re.search(ai_kw, title) or len(re.findall(ai_kw, text)) >= 3):
            continue  # only lead with the AI work when the role is clearly about AI
        score = base + 3 * hits(title, kws) + min(hits(text, kws), 6) * 0.6
        if tab == "shreyash-backend" and ("IPsec" in fact or "BGP" in fact) and not re.search(r"network|vpn|security|routing", text):
            score -= 3  # networking-only facts don't help a generic backend role
        scored.append((score, -i, fact))
    top = [f for _, _, f in sorted(scored, reverse=True)[:2]]
    extra = ""  # no personal-project line in emails (Shreyash, Dec 21)
    return INTRO[tab] + " " + " ".join(top) + extra


def main():
    redo = "--redo" in sys.argv
    jobs = json.load(open("jobs/data/jobs.json"))
    scored = json.load(open("jobs/data/scored.json"))
    n = 0
    for j in jobs["jobs"]:
        r = scored["jobs"].get(f"{j['tab']}:{j['id']}")
        if not r or r.get("verdict") not in ("Apply", "Maybe") or (r.get("pitch") and not redo):
            continue
        r["pitch"] = pitch_for(j)
        n += 1
    json.dump(scored, open("jobs/data/scored.json", "w"), indent=2, ensure_ascii=False)
    print("pitches written:", n)


if __name__ == "__main__":
    main()
