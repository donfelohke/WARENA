# WARP-002 — Decentralised Network Qualification Laboratory

**Date:** 24 December 2026  
**Status:** RESEARCH / TEST PLAN — NOT EXECUTED  
**Parent:** African Digital Sovereignty programme

## Purpose
Define a reproducible, non-production comparison of GNUnet/GNS, Yggdrasil, libp2p and conventional WireGuard networking. This is workload-based qualification, not a universal ranking.

## 1. Candidate boundaries

| Candidate | Category | Primary test question | Important boundary |
|---|---|---|---|
| GNUnet + GNS | Integrated decentralised network and naming ecosystem | Can GNS and selected peer services meet local-first naming/service workloads? | GNUnet 0.29 is early alpha; GNS is most mature; wider stack remains in development |
| Yggdrasil | Encrypted IPv6 overlay router | Can a small operator-managed mesh provide resilient node reachability? | Project describes itself as alpha; DNS/service naming is out of scope |
| libp2p | Modular P2P application networking stack | Can an application implement peer discovery, transport negotiation, relay and pub/sub? | Library/protocol stack, not an IP mesh router or turnkey network |
| WireGuard | Conventional encrypted point-to-point tunnel | What is the simplest reliable baseline for site-to-site and remote access? | Coordination and peer configuration remain operational responsibilities |

Primary evidence:
- GNUnet status: https://docs.gnunet.org/v0.29.x/status.html
- Yggdrasil: https://yggdrasil-network.github.io/
- Yggdrasil implementation: https://yggdrasil-network.github.io/implementation.html
- libp2p: https://libp2p.io/
- libp2p relay: https://libp2p.io/docs/circuit-relay
- libp2p pub/sub: https://libp2p.io/docs/pubsub
- WireGuard: https://www.wireguard.com/

## 2. Research questions
1. Which system provides the required layer: IP reachability, application peer transport, naming, discovery or encrypted site connectivity?
2. How does each behave under intermittent WAN, NAT, asymmetric links and node churn?
3. What are CPU, RAM, storage, latency, throughput and power costs on low-resource edge hardware?
4. What metadata remains visible to peers, relays, bootstrap services, operators and upstream providers?
5. Can a community operator provision, monitor, recover and upgrade the system?
6. Can configurations and results be independently reproduced?

## 3. Lab topology
Use disposable virtual machines or isolated test hardware. No production routes, customer networks, live accounts or public services.

- Node A: community hub / local services.
- Node B: remote peer / community access point.
- Node C: second remote peer / alternate path.
- Node D: observer and metrics collector.
- Link profiles: LAN; constrained WAN; high latency; packet loss; intermittent link; NAT; full partition.
- Workloads: local naming; static content; file transfer; request/response; pub/sub; service discovery; reconnect and state reconciliation.

Record exact OS image, kernel, package version, source commit, build flags, configuration, topology, clock source, hardware and test data. Synthetic content only.

## 4. Controlled test matrix

| Test ID | Scenario | Measurement | Pass evidence |
|---|---|---|---|
| NET-01 | Two-node initial join | Setup steps, time, failures | Repeated clean setup record |
| NET-02 | Three/four-node topology | Reachability matrix | Complete observed peer matrix |
| NET-03 | NAT and relay | Connection success, relay dependency | Repeatable result by NAT profile |
| NET-04 | WAN impairment | RTT, loss, throughput, recovery | Raw measurements and scripts |
| NET-05 | Partition/rejoin | Recovery time, stale state, duplicates | Event timeline and reconciliation |
| NET-06 | Node/key rotation | Identity continuity, revocation | Documented lifecycle and recovery |
| NET-07 | Name/service discovery | Resolution latency and failure modes | Explicit resolver and trust model |
| NET-08 | Local-only operation | Service availability with WAN removed | Successful local workload |
| NET-09 | Resource profile | CPU, RSS, disk, bytes, energy proxy | Repeated measurements and hardware metadata |
| NET-10 | Security review | Exposed listeners, metadata, firewall needs | Threat model and packet/config inspection |
| NET-11 | Upgrade/rollback | Compatibility and recovery | Reproducible upgrade and rollback log |
| NET-12 | Operator usability | Time, error rate, documentation gaps | Observed task record with consent |

## 5. Threat model
Consider malicious peers; compromised relay/bootstrap; compromised endpoint; hostile local network; ISP/backhaul observer; traffic analysis; key theft; denial of service; partition; operator error; software supply-chain compromise.

Do not equate end-to-end encryption with anonymity. Document:
- Which endpoints know peer identities and addresses.
- Which relay/bootstrap nodes observe metadata.
- Whether timing, volume, topology and participation can be correlated.
- Whether names are authenticated and how revocation works.
- How keys are generated, stored, backed up, rotated and recovered.
- What happens when a node is compromised or lost.

GNUnet 0.29 status explicitly notes a small network, inability to provide strong anonymity at present and known mobile privacy issues. Yggdrasil documentation describes its public network as untrusted and recommends an IPv6-capable firewall.

## 6. Evaluation rubric
Score each dimension 0–5 only after evidence exists. Use NOT-TESTED rather than a guessed score.
- Functional fit (25%)
- Resilience and partition behaviour (15%)
- Security/privacy evidence (15%)
- Resource efficiency (10%)
- Operator maintainability (15%)
- Reproducibility and packaging (10%)
- Interoperability and migration (10%)

Weights are provisional. A candidate cannot pass if it fails a critical safety or operational requirement, regardless of weighted score.

## 7. WARENA baseline hypothesis
- WireGuard: conventional baseline for secure site-to-site connectivity.
- Yggdrasil: candidate for overlay routing experiments.
- libp2p: candidate when the workload is an application-level P2P protocol.
- GNUnet/GNS: research candidate for decentralised naming and integrated peer services, with component maturity gates.

Do not select one winner before workload and threat-model definition. A hybrid is acceptable only where boundaries, routing, trust and operations are explicit.

## 8. Execution gates
A — preparation: disposable environment, test scripts, pinned sources and rollback plan approved.  
B — functional: basic topology and workloads pass.  
C — resilience: partitions, NAT and recovery behaviours measured.  
D — security: threat model, packet review, key lifecycle and firewall review completed.  
E — operations: independent operator reproduces setup and recovery.  
F — decision: architecture decision record identifies workload, rejected alternatives, evidence, residual risk and owner.

No gate has been executed by authoring this plan.

## 9. Evidence record template
For every run capture: run ID; date/time; operator; host/hardware; OS/kernel; package version and commit; topology; configuration digest; commands; test data; raw outputs; metric units; failures; recovery; interpretation; limitations; reviewer. Never commit private keys, credentials, personal data or sensitive network details.

**Disposition:** research test plan only. No packages installed, network configured, benchmark run or deployment performed.
