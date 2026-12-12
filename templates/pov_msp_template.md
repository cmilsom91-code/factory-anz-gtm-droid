# 14-Day Mutual Success Plan (POV) — {{ACCOUNT_NAME}} x Factory AI

## 1. Executive Sponsorship & Governance
* **Economic Buyer (CIO / CTO):** {{ECONOMIC_BUYER}}
* **Security & Risk Gatekeeper (CISO):** {{CISO_OWNER}}
* **Technical Champion (VP Platform / Engineering):** {{TECH_CHAMPION}}
* **Factory AI Pod:** Chris Milsom (Enterprise AE) + ANZ Solutions Engineering Lead
* **Target Cloud & Marketplace Alignment:** {{CLOUD_STACK}} (Committed Spend Drawdown + Bedrock/Vertex Routing)

## 2. Deployment Architecture (Zero-Trust Perimeter)
* **Deployment Mode:** Factory Private (Single-Tenant In-VPC)
* **Model Routing:** Factory Router connected to {{ACCOUNT_NAME}} managed LLM endpoints (Zero data retention, zero model training)
* **Target Repositories:** 2 non-production / sandbox microservices (1 legacy refactoring target, 1 CVE remediation backlog)

## 3. Agreed Success & Exit Criteria
| Metric | Baseline (Pre-POV) | Target Exit Criteria (Day 14) | Verification Method |
| :--- | :--- | :--- | :--- |
| **Critical / High CVE Remediation** | Manual triage & PR creation (days/weeks) | >= 80% of scoped CVEs patched with passing CI tests | GitHub/GitLab PR audit log + Snyk/SARIF rescan |
| **Legacy Refactoring & Test Coverage** | < 40% unit test coverage on target module | >= 90% `pytest` coverage + zero regression defects | Automated CI coverage report |
| **Open-to-Merge PR Cycle Time** | {{BASELINE_PR_TIME}} | >= 50% reduction in engineering review/rework cycles | Git telemetry + lead engineer sign-off |
| **Token & Compute Unit Economics** | Uncapped / opaque token spend | Predictable per-PR cost within Factory Router budget | Factory Router telemetry export |

## 4. 14-Day Execution Schedule
* **Days 1–2 (Environment & InfoSec):** Provision Factory Private in-VPC connector, configure `AGENTS.md` paved-road guardrails, connect Jira/Rovo & Snyk webhooks.
* **Days 3–7 (Sprint 1 — Autonomous CVE & Dependency Patching):** Execute Droids across 15–20 real backlog tickets; review PR quality with platform leads.
* **Days 8–12 (Sprint 2 — Legacy Module Refactoring & Test Generation):** Run Code & Review Droids against legacy payment/core service; benchmark unit economics.
* **Days 13–14 (Executive Readout & Commercial Alignment):** Present measured ROI and unit-economics readout to CIO/CISO; finalize Marketplace order form.
