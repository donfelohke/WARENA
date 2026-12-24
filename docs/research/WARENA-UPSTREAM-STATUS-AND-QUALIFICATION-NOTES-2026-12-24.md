# WARENA — Upstream Status and Qualification Notes

**Date:** 24 December 2026  
**Status:** SOURCE-LED UPSTREAM RESEARCH / NOT QUALIFIED  
**Authority:** WARENA owns technical interpretation and qualification planning. This note does not replace the Technology Constitution or the specialist programme records.  
**Boundary:** No package build, host installation, device test, payment integration, benchmark, procurement or deployment is claimed.

## GNU Guix 1.6.0

The upstream release process is evidenced by the 1.6.0 release-team freeze announcement and its later confirmation that the toolchain/transition freeze was in effect on master. The minimal manifest was updated in November 2026 for the 1.6.0 release line.

**Do not label 1.6.0 as released on this evidence alone.** Confirm a final upstream release artefact, signed checksum/signature and canonical source tag before changing the release-state field. WARENA's candidate pin, channel authentication and substitute trust remain separate acceptance gates.

Sources:
- https://www.mail-archive.com/guix-devel%40gnu.org/msg76332.html
- https://www.mail-archive.com/guix-devel%40gnu.org/msg76518.html
- https://mid.mail-archive.com/guix-commits%40gnu.org/msg405959.html

## GNU Guile 3.0.12

GNU's download information identifies 3.0.12 as the latest stable 3.0.x release. This upstream version observation does not establish availability in the selected Guix revision. Verify package definition, source hash, build inputs and tests against the authenticated WARENA Guix pin.

Source:
- https://www.gnu.org/software/guile/download/

## GNUnet 0.29.0

GNUnet 0.29.0 was released on 20 August 2026. Its own 0.29 status documentation calls GNUnet an early-stage research project and distinguishes component maturity:
- GNS is the most mature component, specified in RFC 9498 with a stable API.
- re:claimID, Messenger, file sharing and VPN remain in development.
- Conversation is experimental.
- CADET has known performance limitations; RPS remains experimental.
- The network is small, major versions may be incompatible, and known privacy issues remain, particularly for mobile users.

**Qualification consequence:** begin with a narrowly scoped GNS evaluation. Do not describe GNUnet as a production-ready anonymity network, and do not infer anonymity from the VPN component.

Sources:
- https://www.gnunet.org/en/news/2026-08-0.29.0.html
- https://docs.gnunet.org/v0.29.x/status.html
- https://git.gnunet.org/gnunet/gnunet/file/NEWS.html

## OpenXR and Monado

Khronos records OpenXR Specification 1.1.65 dated 16 October 2026. New ratified extensions include spatial object/mesh tracking, spatial plane labels, spatial entity archetypes, app-consumed swapchain formats and a standard permission string for detailed hand-tracking data.

Monado's changelog records development through 22 December 2026, including device-role reassignment and XRT interface work. This is upstream activity, not a claim that a particular headset, driver, firmware or GPU stack is supported.

**Qualification consequence:** pin headers, loader, runtime, driver, firmware, graphics stack and extension set as one test configuration. Query extension support at runtime; never infer it from the OpenXR version alone.

Sources:
- https://github.com/KhronosGroup/OpenXR-Docs/blob/main/CHANGELOG.Docs.md
- https://github.com/KhronosGroup/OpenXR-Docs/commit/18ebc03
- https://monado.pages.freedesktop.org/monado/_c_h_a_n_g_e_l_o_g.html

## PAPSS and PesaLink: technical connectivity is not usage evidence

PAPSS announced a partnership with PesaLink on 26 February 2026, describing 24/7 cross-border payments into Kenyan banks and mobile-money operators in local currencies. The Central Bank of Kenya's Financial Sector Stability Report 2025 gives a separate June 2026 snapshot of PAPSS direct participation and extended-network reachability.

Do not conflate:
- direct PAPSS participation;
- extended-network reachability;
- technical connectivity;
- product/corridor enablement;
- actual transactions, settlement outcomes and customer prices.

The public announcement and network counts do not establish Kenyan corridor volume, lower customer costs, universal participant enablement, liquidity depth or end-to-end settlement finality. GNU Taler, PAPSS, PesaLink and M-PESA are different system types and institutional arrangements.

**Boundary:** no payment integration or financial service is authorised or claimed. NAKEBUSEN remains the sole FELOH commercial transaction interface.

Sources:
- https://papss.com/media/pesalink-and-papss-unlock-cross-border-payments-in-local-currencies-in-kenya/
- https://www.centralbank.go.ke/uploads/financial_sector_stability/819597526_Kenya%20FInancial%20%20Sector%20Stability%20Report%202025.pdf

## Required evidence before qualification

For each candidate, record:
1. canonical upstream source, tag/commit, date and signature/checksum verification;
2. licence and dependency closure;
3. exact WARENA workload and system boundary;
4. pinned build/runtime/driver configuration;
5. reproducible build or controlled test evidence;
6. security, privacy, recovery and failure behaviour;
7. acceptance criteria, results, uncertainty and known limitations;
8. explicit decision owner and status: RESEARCH, CANDIDATE, PROTOTYPE, QUALIFIED or DEPLOYED.

Upstream release notes are change evidence. They are not WARENA compatibility tests.
