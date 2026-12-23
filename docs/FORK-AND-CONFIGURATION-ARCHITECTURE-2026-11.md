> **Ownership correction — 23 December 2026:** This dated 9 November architecture note originally described the Guile compositor and Home service as `donfelohke` forks. The authenticated repository inventory establishes that both projects are externally owned by `engstrand-config`. This document now treats them as external upstream references. WARENA owns its configuration and integration policy, not either project's code or maintenance. Historical wording in older records is superseded by this correction.

# WARENA External Reference and Configuration Architecture

**Document ID:** WARENA-FORK-ARCH-2026-11  
**Date:** 2026-11-09  
**Status:** RESEARCH / UPSTREAM INTEGRATION NOTE  
**Owner:** WARENA Systems  
**Governing rule:** specification ≠ implementation ≠ verification ≠ deployment.

## 1. Decision summary

`donfelohke/WARENA` is the WARENA-owned configuration repository. It is the home for RDE configuration notes, Guix Home integration policy, system architecture, stack register, desktop decisions and maintenance policy.

There is **no** separate `warena-rde` repository.

Two independently owned external projects are relevant references for the Guile-native compositor stack. WARENA does not claim ownership of either project:

| Repository | Role |
|------------|------|
| [engstrand-config/dwl-guile](https://github.com/engstrand-config/dwl-guile) | External Guile-configurable Wayland compositor project |
| [engstrand-config/home-service-dwl-guile](https://github.com/engstrand-config/home-service-dwl-guile) | External Guix Home integration project |

WARENA documents possible integration with these external projects. Their owners maintain their respective code and histories. WARENA may pin, evaluate or configure them as dependencies, subject to verified upstream revisions, licences and compatibility; it does not imply a fork, patch set or maintenance authority.

## 2. Repository map

| Repository | Purpose | Action |
|------------|---------|--------|
| **donfelohke/WARENA** | Configuration home: RDE, Guix Home policy, architecture, stack register, runbooks | Existing — authoritative |
| **engstrand-config/dwl-guile** | External Guile-configurable compositor project | Independently maintained upstream; FELOH ownership not claimed |
| **engstrand-config/home-service-dwl-guile** | External Guix Home service integration | Independently maintained upstream; FELOH ownership not claimed |
| **abcdw/rde** | Declarative RDE environment | Keep upstream; pin as dependency |
| **gptel** | Emacs LLM interface | Keep upstream; install via package channel |
| **engstrand-config/guix-dotfiles** | Reference architecture study only | Reference only — do not inherit whole system |

## 3. Ownership and maintenance policy

1. **WARENA owns policy.** Channel pins, integration decisions, host inventory templates, recovery procedures and evidence status live in this repository.
2. **External projects own their code history.** WARENA records exact upstream revisions and keeps any local configuration or integration code in WARENA. Do not describe external work as a FELOH fork or patch.
3. **Upstream remains the source of truth.** Record the exact external revision tested. Referencing or pinning a dependency does not mean modification, installation or deployment.
4. **Licences.** Verify the current licence at the exact upstream revision before reuse or redistribution. Preserve upstream notices and provenance; do not imply ownership or relicense external code.
5. **No silent LIVE claims.** Presence of an external repository or a WARENA configuration reference is not evidence of a working session on any host.

## 4. Upstream provenance (research notes)

### dwl-guile

- Upstream: https://github.com/engstrand-config/dwl-guile  
- Based on dwl v0.4 and wlroots 0.16.x (per upstream README).  
- Latest observed release tag in research: v2.0.2.  
- Goal: minimal dwm-like Wayland compositor with Guile configuration and optional REPL.  
- Compatibility risk is high relative to current Guix/wlroots; treat as experimental until qualification gates pass.

### home-service-dwl-guile

- Upstream: https://github.com/engstrand-config/home-service-dwl-guile  
- Provides Guix Home service and channel introduction for dwl-guile.  
- Record the exact compositor upstream revision when testing compatibility; no local fork or patch set is asserted.

### RDE (abcdw/rde)

- Prefer as a **pinned upstream dependency**.  
- Do not fork solely for configuration ownership; configuration belongs in WARENA.

## 5. Desktop-stack relationship

This architecture supports the Guile-native research track described in:

- [DESKTOP-ARCHITECTURE.md](./DESKTOP-ARCHITECTURE.md)  
- [desktop-stack-decision-2026-11.md](./desktop-stack-decision-2026-11.md)  

Current research preference remains:

- **Foundation:** GNU Guix + RDE  
- **Practical Wayland candidate:** Niri + Noctalia v5  
- **Fallback baseline:** Sway  
- **Guile-native research:** dwl-guile (via the external upstream projects above)  
- **Comparator only:** Nix/NixOS  

No host deployment is authorised by this document. The external projects remain outside FELOH repository ownership.

## 6. Implementation sequence (research)

1. Record channel and commit pins in STACK-REGISTER and a future channel-lock note.  
2. Evaluate the external dwl-guile upstream at a recorded revision in a disposable Guix environment.  
3. Test the external home-service-dwl-guile integration against the recorded compositor revision.  
4. Run session lifecycle, display, input and recovery checks on identified hardware.  
5. Promote maturity only when host evidence exists (see STACK-REGISTER promotion rules).

## 7. Non-goals

- No production migration to an external compositor project as the default session.  
- No claim that dwl-guile or its Home service is installed on any WARENA host.  
- No inheritance of engstrand-config/guix-dotfiles as a whole system configuration.  
- No separate warena-rde repository.

## 8. Related documents

- [STACK-REGISTER.md](./STACK-REGISTER.md)  
- [DESKTOP-ARCHITECTURE.md](./DESKTOP-ARCHITECTURE.md)  
- [desktop-stack-decision-2026-11.md](./desktop-stack-decision-2026-11.md)  
- [EVIDENCE-STATUS.md](./EVIDENCE-STATUS.md)  
- [reproducibility-plan.md](./reproducibility-plan.md)  
