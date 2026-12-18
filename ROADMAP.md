# Zion-sewers roadmap

Generated from live issue data by `scripts/generate_roadmap.py`.
Do not edit by hand. Regenerate weekly or after a taxonomy change.
Last generated: 2026-12-18. Totals: 210 open issues, 40 epics, 17 orphans.


## agentgate

Open issues: 28. type:epic 4, type:research 3, type:story 19, type:subtask 2. Orphans: 1.

Next three units:
- #20 [type:story P2] feat(agentgate): Sabotage-eval admission suite: backdoor + sandbagging, aggregated monitors
- #23 [type:story P2] feat(agentgate): A_safe(s): explicit allowed-action set between decision and execution
- #34 [type:story P2] feat(agentgate): Four-phase task lifecycle: authorize -> execute -> settle -> chargeback

### Epic #297: feat(agentgate): epic(gate): Judge calibration, abstention, and verdict stability (3 children)
- #87 [type:story P2 office:platform] feat(agentgate): Judge calibration ledger: proper scoring rules on a rolling window
- #105 [type:story P2 office:platform] feat(agentgate): Leave-one-out evidence-stability gate: a verdict that flips on single-evidence ablation must ABSTAIN
- #106 [type:story P2 office:platform] feat(agentgate): Multimodal judge-disagreement must ABSTAIN: never average away a split panel

### Epic #298: feat(agentgate): epic(execution): Execution safety, action fencing, and lifecycle (14 children)
- #20 [type:story P2 office:platform] feat(agentgate): Sabotage-eval admission suite: backdoor + sandbagging, aggregated monitors
- #23 [type:story P2 office:platform] feat(agentgate): A_safe(s): explicit allowed-action set between decision and execution
- #34 [type:story P2 office:platform] feat(agentgate): Four-phase task lifecycle: authorize -> execute -> settle -> chargeback
- #42 [type:story P2 office:platform] feat(agentgate): Pre-tooluse deny guard on the agent's own tool calls
- #44 [type:story P2 office:platform] feat(agentgate): Tiered memory-store gate: deterministic classifiers before the LLM judge
- #57 [type:story P2 office:platform] feat(agentgate): Structured claim schema: fact requires source ref, opinion is a non-bypassable tag
- #93 [type:story P2 office:platform] feat(agentgate): Executor-cancellation fencing: post-cancellation thread results quarantined by session identity
- #94 [type:story P2 office:platform] feat(agentgate): Fan-out input discipline: exceptions-as-values plus judge response-contract validation
- #122 [type:story P2 office:platform] feat(agentgate): Deliberate judge-rollout policy: staged traffic steps, relative promotion tolerances, minimum-evidence gate, hard rollback at 2x stable error
- #123 [type:story P2 office:platform] feat(agentgate): Sampling boundary: the decision ledger is exhaustive - only trace payloads may be sampled
- #124 [type:story P2 office:platform] fix(agentgate): Judge-transport health classification: slow is not dead - startup grace plus consecutive-failure threshold before a judge is declared unreachable
- #129 [type:story P2 office:platform] feat(agentgate): Session latency decomposition: every multi-step session report splits generation / external / queue time, and an optimisation claim targeting a minor component is flagged misdirected
- #206 [type:subtask P2 office:platform] fix(agentgate): Online changepoint wiring: mid-run interruption + gate consumption (follow-up of #199)
- #235 [type:story P2 office:platform] feat(agentgate): [evolution] Stuck-loop tripwire: narrow retry without instrument revision

### Epic #299: feat(agentgate): epic(frontier): Frontier planners and probes (3 children)
- #197 [type:story P3 office:platform] feat(agentgate): Frontier: MCTS-over-git planner (tree search over repo states)
- #200 [type:story P3 office:platform] feat(agentgate): Frontier: embedding probes — learned support-direction vectors over (claim, evidence)
- #202 [type:subtask P2 office:platform] feat(agentgate): MCTS git-state adapter: real repo demo (follow-up of #197)

### Epic #300: feat(agentgate): epic(research): Research program and reading transfer (3 children)
- #244 [type:research P3 office:research] research(agentgate): [research] Keep reading list 2026-10-14: VoI, Bayesian experimental design, POMDP, SMC, EIG, QuestBench
- #279 [type:research P3 office:research] research(agentgate): Coverage
- #292 [type:research P3 office:research] research(agentgate): E-0207 Prompt Stability Scoring: judge prompt stability unmeasured, Jev numbers are single-wording point estimates

### Orphans (no genuine epic fit)
- #43 [type:story P2] feat(agentgate): [company-vision] Backlog: homeless mechanisms from the source catalog (no natural repo)

## arena

Open issues: 54. type:epic 3, type:research 1, type:story 47, type:task 3. Orphans: 0.

Next three units:
- #54 [type:story P2] feat(arena): Generalization guarantee required for every learned component
- #55 [type:story P2] fix(arena): Behavior barcodes + regime-change detection over persona traces
- #59 [type:story P2] fix(arena): Expected-cost regression gate: memoization-adjusted per-request cost model (AIGUIDE ch.11)

### Epic #164: feat(arena): epic(eval): Eval validity gates (32 children)
- #35 [type:research P3 office:research] research(arena): Evaluate Xiaomi MiMo 7000+ RL task environments as benchmark substrate
- #54 [type:story P2 office:platform] feat(arena): Generalization guarantee required for every learned component
- #59 [type:story P2 office:platform] fix(arena): Expected-cost regression gate: memoization-adjusted per-request cost model (AIGUIDE ch.11)
- #61 [type:story P2 office:platform] feat(arena): Effective-reasoning-depth scaling: report the depth breakpoint, not a single accuracy number
- #63 [type:story P2 office:platform] feat(arena): Decoding-stability matrix: repeated-run agreement, flip rate, and single-step cascade injection
- #64 [type:story P2 office:platform] feat(arena): Capability-elicitation ladder for adversarial evals: report naive vs elicited capability, never elicited-only
- #65 [type:story P2 office:platform] feat(arena): Sandbagging-detection asymmetry: split detection metrics by sabotage type, never a single headline number
- #66 [type:story P2 office:platform] fix(arena): Groundedness triangle: coverage / faithfulness / citation-correctness as separate eval axes with hold-fixed disentanglement
- #68 [type:story P2 office:platform] fix(arena): Partition-boundary failure metrics + leading/lagging signal ordering in eval regressions (eval_5 ch.5)
- #70 [type:story P2 office:data] fix(arena): Proxy-validity suite: every sensor tested against human-labeled failure cases, false-pass rates reported
- #73 [type:story P2 office:platform] feat(arena): Malformed/duplicate/reordered call injection: verify fail-closed behavior
- #75 [type:story P2 office:platform] feat(arena): Error-class-level gates + edge-case budgets: write gates at error classes, not aggregate scores (eval_2 ch.2)
- #77 [type:story P2 office:platform] feat(arena): Causal-grounding ablation battery: evidence-removal + counterfactual pairs as a separate gate axis
- #78 [type:story P2 office:platform] feat(arena): Positional hallucination probe: hallucination rate by output token position, length-conditional policy
- #79 [type:story P2 office:platform] fix(arena): Inference-ladder failure attribution harness (eval_8 ch.8)
- #81 [type:story P2 office:platform] feat(arena): Boundary-error taxonomy + per-field robustness budgets for extraction eval (eval_9 ch.9)
- #82 [type:story P2 office:platform] feat(arena): Label-schema consistency audit as an eval pre-gate: schema fault vs model fault (eval_9 ch.9)
- #83 [type:story P2 office:platform] feat(arena): Stage-substitution honesty: declare substituted pipeline stages, reject end-to-end claims from isolated runs (eval_9 ch.9)
- #84 [type:story P2 office:platform] feat(arena): Token drop-rate battery: drop rate stratified by sequence length, token position, task type, and serving load
- #88 [type:story P2 office:platform] feat(arena): Metric-claim alignment gate: the metric must answer the claim
- #89 [type:story P2 office:platform] feat(arena): Fused-channel ablation eval: no dead channels hiding behind the fusion layer
- #90 [type:story P2 office:platform] feat(arena): Bounded fan-out: every parallel eval fan-out declares an explicit ceiling with documented rationale
- #91 [type:story P2 office:platform] feat(arena): Evaluation-awareness probe: behavior delta under believed observation (mimicry vs competence)
- #94 [type:story P2 office:platform] feat(arena): Comparison ledger + multiplicity control for best-of-K benchmark claims
- #102 [type:story P2 office:platform] fix(arena): Differential new-failure gating: gate on failures new vs a live-equivalent baseline, report culprit set, never absolute counts
- #103 [type:story P2 office:platform] feat(arena): Shewhart monitoring for suite score streams: control limits plus run rules, so slow drift is a signal with a false-alarm budget
- #105 [type:story P2 office:platform] fix(arena): Workload-realism gate: selection and capacity claims require the declared production workload matrix, not a fixed-length cell
- #106 [type:story P2 office:platform] feat(arena): Capacity claims require a concurrency saturation sweep: report the knee, never a single-point throughput
- #107 [type:story P2 office:platform] feat(arena): Tail-ratio gate: a result whose P99/P50 ratio explodes cannot pass on its average or median
- #112 [type:story P2 office:platform] feat(arena): Outcome-only eval is blind to lucky passes (AgentLens, NeurIPS 2026)
- #153 [type:story P2 office:platform] feat(arena): feat(arena): Idea
- #154 [type:task P2 office:platform] test(arena): Coverage

### Epic #165: feat(arena): epic(retrieval): Retrieval and embedding evaluation (8 children)
- #67 [type:story P2 office:data] feat(arena): Hard-negative retrieval/embedding eval: recall@K/MRR, under/over-retrieval, drift, modality imbalance
- #74 [type:story P2 office:data] feat(arena): Contamination triage pipeline: 3-tier overlap detection + versioned holdouts for gate-driving suites (eval_2 ch.2)
- #85 [type:story P2 office:platform] feat(arena): Dedup-before-aggregation gate: at-least-once trace delivery must not move benchmark scores (system-design notes §12)
- #86 [type:story P2 office:platform] feat(arena): Query-expansion attribution eval: measure what expansion adds, not just aggregate hit rate
- #87 [type:story P2 office:platform] feat(arena): RAFT-style distractor-robustness battery: irrelevance-influence score + adversarial near-duplicates
- #93 [type:story P2 office:data] feat(arena): Embedding structure battery: geometric sanity + relation preservation
- #97 [type:story P2 office:platform] feat(arena): Retrieval-unit self-containment pre-gate: units must be interpretable in isolation
- #104 [type:story P2 office:platform] feat(arena): Cold-start contamination control: declared warmup probes gate scoring; cold-served cases are quarantined, never scored

### Epic #166: fix(arena): epic(trajectory): Trajectory, process, and failure-mode evaluation (11 children)
- #55 [type:story P2 office:platform] fix(arena): Behavior barcodes + regime-change detection over persona traces
- #60 [type:story P2 office:data] fix(arena): Conversational failure signals mined into eval: implicit feedback → gate inputs
- #62 [type:story P2 office:platform] feat(arena): Step-coherence battery + faithfulness probes: score the trace, not just the answer
- #69 [type:story P2 office:platform] fix(arena): Evaluator-to-failure-mode selection matrix: cheapest-first evaluator ladder wired into the benchmark harness
- #71 [type:story P2 office:platform] feat(arena): Dream-state replay harness: recompute sampled historical answers, diff, drift taxonomy
- #72 [type:task P2 office:platform] test(arena): Verifier false-pass tests: generator and critic agree but both misinterpret
- #76 [type:task P2 office:platform] test(arena): Pre-deployment dispatch simulation: k=actor-count assignment-concentration readiness test
- #80 [type:story P2 office:platform] feat(arena): Final-state equivalence grading: grade the state, not the trajectory (eval_8 ch.8)
- #92 [type:story P2 office:platform] feat(arena): Decision-hygiene eval axes: grade the process, not the outcome (anti-resulting)
- #100 [type:story P2 office:platform] fix(arena): Failure-mode lens battery: declared lens -> cover -> nerve summary of trace batches; novel node/edge structure gates the release
- #101 [type:story P2 office:platform] feat(arena): Scale-separated eval reporting: step/subtask/trajectory strata; end-to-end-only scores cannot gate releases

## rat

Open issues: 31. type:bug 5, type:epic 3, type:story 23. Orphans: 0.

Next three units:
- #135 [type:bug P0] feat(rat): [security] server_command (potentially secret-bearing) is logged to stderr and embedded in JSON/SARIF reports
- #136 [type:bug P0] feat(rat): [security] to_table truncates findings at 20 in fuzz order — critical findings can be hidden from the default output
- #132 [type:bug P1] fix(rat): [security] One slow response poisons the whole campaign: timeout kills the server, every later payload scores CRASH

### Epic #179: feat(rat): epic(guard): Guard correctness and fail-closed behavior (6 children)
- #95 [type:story P2 office:platform] feat(rat): Rule registry keyed by bare strings in a security repo
- #132 [type:bug P1 office:platform] fix(rat): [security] One slow response poisons the whole campaign: timeout kills the server, every later payload scores CRASH
- #133 [type:bug P1 office:platform] feat(rat): [security] info-leak detector false-positives on the fuzzer's own payload keywords reflected by the server
- #134 [type:bug P1 office:platform] feat(rat): [security] Transport never validates JSON-RPC response ids; unsolicited notifications poison the stream
- #135 [type:bug P0 office:platform] feat(rat): [security] server_command (potentially secret-bearing) is logged to stderr and embedded in JSON/SARIF reports
- #136 [type:bug P0 office:platform] feat(rat): [security] to_table truncates findings at 20 in fuzz order — critical findings can be hidden from the default output

### Epic #180: feat(rat): epic(evasion): Injection, evasion, and trust boundaries (12 children)
- #80 [type:story P2 office:platform] feat(rat): Choke-point write functions: one function per write channel with allowlists; deny everything else
- #81 [type:story P2 office:platform] feat(rat): Trust-tiered source model with cross-tier chain denial
- #82 [type:story P2 office:platform] feat(rat): Credential-hiding tool mediation: agents request operations, receive results only
- #83 [type:story P2 office:platform] feat(rat): Idempotency keys on mutating tool calls; RFC 9457 structured errors
- #87 [type:story P2 office:platform] feat(rat): Embedded-instruction override resistance: split grounding-conflict vs instruction-injection, override-resistance as hard gate
- #88 [type:story P2 office:platform] feat(rat): Recovery-strategy battery under fault injection (eval_8 ch.8)
- #89 [type:story P2 office:platform] docs(rat): Document-field reconciliation gates: deterministic validators on extracted structured data before it is trusted (eval_9 ch.9)
- #92 [type:story P2 office:platform] feat(rat): Rejection-response contract: blocks must cite the fired rule and leak zero evidence
- #99 [type:story P2 office:platform] fix(rat): Multi-tenant memory scoping fails loudly; cross-user aggregates need a contributor quorum
- #102 [type:story P2 office:platform] feat(rat): Scope entry-exit oscillation tripwire: flag clauses that enter and leave session scope mid-session
- #103 [type:story P2 office:platform] feat(rat): Evasion-as-domain-deformation: block-to-allow flips require evasion cost above threshold
- #104 [type:story P2 office:platform] feat(rat): MCP chaos MITM provider (Rust): deterministic fault injection + flight recorder

### Epic #181: feat(rat): epic(ops): Resilience under fault, load, and chaos (10 children)
- #78 [type:story P2 office:platform] feat(rat): Runtime safety canary probes with consumer-handoff interception + slice-based safety floors (eval_5 ch.5)
- #79 [type:story P2 office:platform] feat(rat): Degraded-tool chaos battery: timeouts, partial responses, schema drift, stale context as standard guard scenarios
- #85 [type:story P2 office:platform] feat(rat): Safety-outcome taxonomy as moderation contract + per-family jailbreak gates (no blended score) (eval_2 ch.2)
- #86 [type:story P2 office:platform] fix(rat): Cold-tool triage: disambiguate broken-in-drills vs rare-in-traffic before remediation; expert readiness score
- #90 [type:story P2 office:platform] feat(rat): Capacity-pressure reroute audit: fallback paths under routing pressure
- #91 [type:story P2 office:platform] fix(rat): Guard-blind-spot chaos axis: account for client-invisible failures — traffic that never reaches the guard (system-design notes §2.3)
- #93 [type:story P2 office:platform] feat(rat): Cross-modality emergent-harm probe battery: the late-fusion blind spot
- #94 [type:story P2 office:platform] feat(rat): Poison-pill shutdown discipline for guard workers; sentinels must be serialization-identity-safe
- #105 [type:story P2 office:platform] fix(rat): Structured quarantine for suppressed guard scenarios: bug-linked, tracker-reconciled, auto-cleanup on sustained pass
- #106 [type:story P2 office:platform] feat(rat): Bounded intake backpressure: queue saturation produces an immediate explicit rejection - a guard timeout must never decay into unexamined passage

## sieve

Open issues: 1. untyped 1. Orphans: 1.

Next three units:
- #70 [untyped ] ci(standard): sieve has no PR and issue format gate

### Orphans (no genuine epic fit)
- #70 [untyped ] ci(standard): sieve has no PR and issue format gate

## night-rick

Open issues: 93. type:bug 3, type:epic 30, type:research 3, type:story 47, type:task 9, untyped 1. Orphans: 12.

Next three units:
- #57 [type:bug P1] feat(night-rick): flow.py calls a working control dead: the state fingerprint never reads document.documentElement
- #430 [type:bug P1] fix(night-rick): strand.py gate is not diff-aware: fails PRs on pre-existing main violations (blocks #420)
- #433 [type:bug P1] feat(night-rick): ship-gate hardcodes HOME=/home/shov/actions-runner/ci-home, breaks self-hosted runs on vm-runner-01

### Epic #5: feat(night-rick): EPIC: Reconcile the contradictions the repo states about itself (0 children)

### Epic #6: feat(night-rick): EPIC: Dead pointers, stubs, and repo-versus-live drift (0 children)

### Epic #7: feat(night-rick): EPIC: Phase D reclamation (0 children)

### Epic #8: feat(night-rick): EPIC: Shrink 1682 tracked files to under 600 (0 children)

### Epic #9: feat(night-rick): EPIC: WSL2 migration and the terminal launcher (0 children)

### Epic #11: feat(night-rick): EPIC: Licensing and privacy blockers on going public (0 children)

### Epic #12: feat(night-rick): EPIC: Wire the Claude Code native surface we already pay for (0 children)

### Epic #13: feat(night-rick): EPIC: Replace the bespoke agent bridge with ACP (0 children)

### Epic #14: feat(night-rick): EPIC: Implement the persona review economy (3 children)
- #97 [type:story P3 office:platform] feat(night-rick): T07 Gastown personas as a working company: delegation, identities, coffee break, memes, cross-session
- #402 [type:story P2 office:platform] feat(night-rick): Adaptation audit: typed verdict per skill/agent, kill the blind copies
- #404 [type:story P2 office:platform] feat(night-rick): Remap personas to software-factory roles with typed contracts

### Epic #15: feat(night-rick): EPIC: Kilo Code integration with a deadline (0 children)

### Epic #16: ci(night-rick): EPIC: Run one workflow under the routing the rules prescribe (0 children)

### Epic #17: feat(night-rick): EPIC: Design foundations that do not exist yet (0 children)

### Epic #18: feat(night-rick): EPIC: The Construct v4, bound to real ledgers (0 children)

### Epic #19: feat(night-rick): EPIC: Absorb open-design and OpenGame (0 children)

### Epic #21: feat(night-rick): EPIC: GitHub repo standards maintained by an agent (0 children)

### Epic #22: feat(night-rick): EPIC: Autonomy ecosystem backlog (0 children)

### Epic #23: feat(night-rick): EPIC: Research transfer, five findings owed (0 children)

### Epic #24: feat(night-rick): EPIC: RTK adoption, measured rather than advertised (0 children)

### Epic #25: feat(night-rick): EPIC: Supply-chain verification so adopting new tools is safe rather than refused (1 children)
- #438 [type:story P2 office:security] feat(night-rick): Vet REA (morluto/rea) for adoption as the Security office reverse-engineering tool

### Epic #26: feat(night-rick): EPIC: Point-in-time reconstruction for state that has no history (0 children)

### Epic #27: feat(night-rick): EPIC: The prose gate measures the ruled form, not the property (0 children)

### Epic #29: feat(night-rick): EPIC: Review work must recompute its own numbers and render what it judges (0 children)

### Epic #31: feat(night-rick): EPIC: Record where the plan was refuted, not only where the code failed (0 children)

### Epic #32: fix(night-rick): EPIC: Fix data structures and interfaces before the first line of code (0 children)

### Epic #33: feat(night-rick): EPIC: Run the artifact through a measurement function instead of rendering it (0 children)

### Epic #34: feat(night-rick): EPIC: Adopt ast-grep so an oracle can tell code from prose about code (0 children)

### Epic #35: feat(night-rick): EPIC: Repo Clear, an enforced standard rather than a written one (2 children)
- #446 [type:task P2 office:platform] feat(night-rick): Collapse the repoclear duplicate/fork backlog (2 doc groups, 19 identical skills, 38 forked skills)
- #450 [type:task P2 office:platform] test(night-rick): Narrow the repoclear artifact segment test (docs/build/ false positive)

### Epic #459: feat(night-rick): epic(standards): Review and coding standards enforcement (30 children)
- #93 [type:research P3 office:research] research(night-rick): T03 External repos and WhatsApp links: absorb file by file, verdict per repo
- #100 [type:research P3 office:research] research(night-rick): T10 Research program: quantum and wavelet, ultrametric and octonion memory, priming, representation engineering
- #101 [type:story P3 office:platform] test(night-rick): T11 Enforcement and standards: definition of done, stack choices, gate and hook latency, background tests
- #363 [type:task P2 office:platform] chore: repo standards + agent surfaces rollout
- #372 [type:story P2 office:platform] feat(night-rick): Memoized review decisions + trigger-conditioned persona execution (AIGUIDE ch.11)
- #375 [type:story P2 office:platform] fix(night-rick): Breaking-change report gate: PRs with changed API contracts fail without a breaking-change report
- #378 [type:story P2 office:platform] feat(night-rick): Placeholder-token detection in deliverables; design-token usage validation
- #379 [type:story P2 office:platform] feat(night-rick): [coding-standard] No mutable default arguments
- #380 [type:story P2 office:platform] feat(night-rick): [coding-standard] Defensive copy of mutable inputs (TwilightBus)
- #381 [type:story P2 office:platform] feat(night-rick): [coding-standard] Fail fast at function entry
- #382 [type:story P2 office:platform] feat(night-rick): [coding-standard] No silent truncation: strict zip
- #383 [type:story P2 office:platform] feat(night-rick): [coding-standard] An iterable must not be its own iterator
- #385 [type:story P2 office:platform] feat(night-rick): [coding-standard] Unambiguous __repr__ (eval-able)
- #386 [type:story P2 office:platform] ci(night-rick): [coding-standard] Type checking is one CI tool, not the arbiter
- #387 [type:story P2 office:platform] feat(night-rick): [coding-standard] Composition over inheritance; explicit ABC/Protocol/mixin discipline
- #388 [type:story P2 office:platform] ci(night-rick): Review gate: block unauditable dispatch — routing trace completeness for multi-actor workflows
- #389 [type:story P2 office:platform] feat(night-rick): Anchoring-resistant reviewer protocol: evidence-first independent verdicts + programmatic-first boundary escalation
- #390 [type:story P2 office:platform] fix(night-rick): Review gate: MoE capacity-config changes must cite drop-rate budget evidence
- #391 [type:story P2 office:platform] feat(night-rick): Review gate: cold-start paths must declare an explicit default policy
- #392 [type:story P2 office:platform] feat(night-rick): [coding-standard] CPU-bound work must not ride ThreadPoolExecutor; cross-process sentinels must be serialization-identity-safe
- #393 [type:story P2 office:platform] feat(night-rick): One verdict concept, three spellings, zero shared types
- #394 [type:story P2 office:platform] test(night-rick): Coding standard: futures are framework-owned; worker functions stay sequentially testable
- #395 [type:story P2 office:platform] feat(night-rick): E-row orphan lint: every enforcement row links mechanism -> live hook; orphans fail CI
- #396 [type:story P2 office:platform] feat(night-rick): [coding-standard] Async-purity panel check: blocking sync calls must not ride async def bodies
- #397 [type:story P2 office:platform] feat(night-rick): E-row: review verdicts must carry a conditional-on block (verdicts are conditional on all modelling assumptions)
- #400 [type:story P2 office:platform] feat(night-rick): [coding-standard] Agent loops must declare termination guardrails (AST review gate)
- #401 [type:story P2 office:platform] feat(night-rick): Review-verdict perturbation stability: verdicts that flip under semantically-null diff perturbations must escalate
- #405 [type:story P2 office:platform] feat(night-rick): Per-check symmetry contracts: declared invariance AND sensitivity, road-sign rule at registration
- #430 [type:bug P1 office:platform] fix(night-rick): strand.py gate is not diff-aware: fails PRs on pre-existing main violations (blocks #420)
- #433 [type:bug P1 office:platform] feat(night-rick): ship-gate hardcodes HOME=/home/shov/actions-runner/ci-home, breaks self-hosted runs on vm-runner-01

### Epic #460: feat(night-rick): epic(skills): Skills corpus health (6 children)
- #103 [type:story P3 office:platform] feat(night-rick): T13 Skills to add: youtube-distill follow-ups, i-have-adhd, transcription on free GPUs, AI-engineer channel sweep
- #377 [type:story P2 office:platform] feat(night-rick): Find-skills tool: task description in, ranked relevant skill list out
- #411 [type:task P2 office:platform] feat(night-rick): pstack skills repair: valid frontmatter + restore maintain-verification-skill
- #412 [type:task P2 office:platform] feat(night-rick): Merge youtube-gemini into youtube-distill (canonical YouTube skill)
- #414 [type:task P2 office:platform] feat(night-rick): Rescue 10 stale skills (deep review 2026-10-10)
- #442 [type:story P2 office:platform] feat(night-rick): Add data-skepticism skills: doesnt-add-up + 8 principle skills

### Epic #461: feat(night-rick): epic(knowledge): Knowledge corpus, books, and RAG (9 children)
- #92 [type:story P3 office:platform] refactor(night-rick): T02 Docs and dirs consolidation: stop piling .md, one structured flow, no scattered specs
- #104 [type:story P3 office:data] feat(night-rick): T14 Books corpus: ingest, index, and use docs/books in planning (Gemini and Symbolica consults)
- #107 [type:story P3 office:data] feat(night-rick): T17 Memory, RAG, and a real database for state: session corpus, SAE, embeddings, dolt
- #120 [type:task P2 office:platform] docs(night-rick): Documentation philosophy and community expectations
- #406 [type:story P2 office:platform] test(night-rick): Review-check selection contract: closure-selected presubmit checks must advertise coverage; undeclared selection falls back loud
- #407 [type:story P2 office:platform] feat(night-rick): Panel checks are processes too: p-chart monitoring of per-check flag rates on a frozen reference corpus
- #421 [type:story P2 office:data] feat(night-rick): Book distillation pipeline: Drive books to anonymized field notes under books/
- #422 [type:task P2 office:data] docs(night-rick): Docs RAG: index the corpus (incl. 27 stranded specs) and evaluate Qdrant vs MongoDB
- #447 [type:task P2 office:platform] refactor(night-rick): Relocate the six research reports from work-docs/ root into work-docs/research/

### Orphans (no genuine epic fit)
- #57 [type:bug P1] feat(night-rick): flow.py calls a working control dead: the state fingerprint never reads document.documentElement
- #94 [type:story P3] feat(night-rick): T04 Launcher, WSL, kitty: the workspace chooser, lane split, terminal errors and screens
- #95 [type:story P3] feat(night-rick): T05 Buzz-style TUI and UI: out-of-distribution, polished, not a report page
- #96 [type:story P3] feat(night-rick): T06 GitHub project management: Zion board, milestones, discussions, Actions minutes
- #98 [type:story P3] feat(night-rick): T08 Provider and coding-agent wiring: kilo, codex, gemini, qwen, nvidia, agy, MCP usage
- #99 [type:story P3] feat(night-rick): T09 Self-hosting, GPU, open models: modal, paperspace, hetzner, tiny models, expert routing
- #102 [type:story P3] feat(night-rick): T12 Operator communication: output shape, ADHD mode, explain simply, satisfaction metrics, fog-of-decisions questions
- #105 [type:story P3] feat(night-rick): T15 Usage and cost: context size, subagent spend, npm global leftovers, session usage
- #106 [type:story P3] feat(night-rick): T16 WSL migration leftovers: repos moved, intent-control-plane authority, sudo, desktop versions
- #443 [type:research P3] research(night-rick): Evaluate Energy-Based Transformers vs diffusion: learned energy scalar as built-in verifier
- #455 [type:story P2] feat(night-rick): claude haiku 5.5 issues
- #458 [untyped ] ci(standard): night-rick has no PR and issue format gate

## pipeburst

Open issues: 2. type:task 1, untyped 1. Orphans: 2.

Next three units:
- #1 [type:task P2] feat(pipeburst): Quick start instructions
- #49 [untyped ] ci(standard): pipeburst has no PR and issue format gate

### Orphans (no genuine epic fit)
- #1 [type:task P2] feat(pipeburst): Quick start instructions
- #49 [untyped ] ci(standard): pipeburst has no PR and issue format gate

## laughtrack

Open issues: 1. untyped 1. Orphans: 1.

Next three units:
- #15 [untyped ] ci(standard): laughtrack has no PR and issue format gate

### Orphans (no genuine epic fit)
- #15 [untyped ] ci(standard): laughtrack has no PR and issue format gate

## harness

Open issues: 0. . Orphans: 0.

