# P versus NP

> **Status:** Open Millennium Prize Problem  
> **Formal question:** Does P equal NP?  
> **Prize:** Clay Mathematics Institute Millennium Prize

## Simple explanation

P and NP are classes of decision problems.

- **P** contains problems that can be solved efficiently by a deterministic computer.
- **NP** contains problems whose proposed solutions can be verified efficiently.
- **P ⊆ NP** is known, but whether NP adds problems that are not in P remains unknown.

The statement `P = NP` means every decision problem with efficiently checkable certificates can also be solved efficiently. The statement `P ≠ NP` means at least one such problem has no polynomial-time solving algorithm.

## Formal problem statement

Let a decision problem be a language L consisting of binary strings that are accepted as yes-instances.

- **P:** L is in P if a deterministic Turing machine decides L in polynomial time.
- **NP:** L is in NP if a polynomial-time verifier exists:

```text
x ∈ L  ⇔  ∃c (|c| ≤ poly(|x|) and V(x,c) accepts)
```

where V runs in polynomial time.

### Question

Prove that P = NP, or prove that P ≠ NP.

## Why this problem matters

A proof would have consequences for:

- algorithms and software optimization;
- cryptography and password or key security;
- operations research and scheduling;
- artificial intelligence and automated reasoning;
- computational biology and simulation;
- the limits of efficient verification and search.

P = NP would not automatically provide simple, practical algorithms. An existence proof might still require exponential constants or impractical implementations. P ≠ NP would not prove that every individual cryptographic system is secure; it would establish only a general worst-case separation.

## Why P is contained in NP

If a deterministic algorithm solves a problem in polynomial time, the algorithm can ignore or derive a certificate and verify the accepted input itself. Therefore:

```text
P ⊆ NP
```

The unresolved question is whether the reverse inclusion also holds.

## NP-complete problems

A problem is NP-complete if:

1. it belongs to NP; and
2. every problem in NP polynomial-time reduces to it.

Examples include:

- Boolean satisfiability (SAT);
- 3-SAT;
- clique;
- vertex cover;
- Hamiltonian cycle;
- graph coloring;
- integer and combinatorial optimization problems.

Cook–Levin established the initial NP-completeness result for Boolean satisfiability. This creates a powerful consequence:

```text
If any NP-complete problem has a polynomial-time algorithm,
then P = NP.
```

Conversely, proving that one NP-complete problem cannot have a polynomial-time algorithm would prove P ≠ NP.

## Known partial results

### Classical results

- P ⊆ NP.
- NP-complete problems exist.
- Polynomial-time reductions preserve membership in P.
- Numerous restricted problem classes have polynomial-time algorithms.
- Exponential-time algorithms are known for many NP-hard problems.

### Separation barriers

Unconditional lower bounds are difficult for general computation models. Important proof barriers explain why many natural techniques fail:

- **Relativization:** Some oracle techniques cannot decide P versus NP.
- **Natural proofs:** A broad circuit-complexity method appears to conflict with strong pseudorandomness assumptions.
- **Algebrization:** Certain algebraic oracle techniques also leave P versus NP unresolved.

These barriers do not prove that P equals NP or that P differs from NP. They identify categories of methods that have not been sufficient on their own.

## Approximation and restricted inputs

For practical purposes, researchers study special cases such as:

- bounded-degree graphs;
- planar graphs;
- sparse formulas;
- fixed-parameter tractable problems;
- randomized algorithms;
- approximation algorithms;
- average-case analysis;
- pseudopolynomial algorithms;
- quantum algorithms.

These results do not resolve P versus NP unless a result is universal across all polynomial-time verifiable problems.

## Promising research approaches

No accepted route has yet resolved P versus NP. Relevant research families include:

1. circuit lower bounds;
2. Boolean function analysis;
3. communication complexity;
4. proof complexity;
5. diagonalization refinements;
6. metamathematical and logical complexity;
7. hardness of search versus decision;
8. pseudorandomness and derandomization;
9. structural characterization of NP-complete problems.

## AI-assisted exploration

AI can assist by:

- organizing known reductions and definitions;
- searching the literature;
- generating candidate counterexamples;
- testing finite or bounded instances;
- checking formal proof candidates;
- detecting missing assumptions or citation errors;
- suggesting proof-verification tasks.

AI cannot establish the full result without a human-checkable proof and independent expert review.

## Verification and acceptance criteria

A P = NP solution should provide:

- a precise polynomial-time algorithm for an accepted NP-complete problem;
- the complete input and output model;
- a rigorous polynomial upper bound on running time;
- proof of correctness for every valid input;
- handling of malformed or edge-case inputs;
- a clear memory or machine-model specification.

A P ≠ NP solution should provide:

- a precise lower-bound theorem;
- a rigorous computational model;
- proof that no polynomial-time algorithm exists for a chosen NP-complete language;
- complete treatment of the lower bound for all required inputs;
- independent verification of the proof's assumptions and logical steps.

Because the problem concerns all algorithms and finite machine descriptions, empirical testing alone is insufficient.

## Possible solution interpretations

### If P = NP

The final proof would establish that every NP problem has a deterministic polynomial-time decision procedure. Consequences would depend heavily on the proof's construction and bounds.

Possible effects include:

- faster exact solutions for broad classes of search problems;
- increased pressure on currently assumed public-key cryptography;
- significant progress in automated search and optimization;
- discovery of practical alternatives or more efficient constructions.

### If P ≠ NP

The final proof would establish that at least one NP problem has no deterministic polynomial-time solution. It would formalize an important separation but may not identify exactly which methods, algorithms, or parameterized classes remain practical.

Possible effects include:

- stronger theoretical foundations for cryptography;
- clearer limits on exact optimization;
- continued need for heuristics and approximation;
- better understanding of inherent worst-case complexity.

## Common misconceptions

- **NP means “not polynomial.”** Incorrect: NP means nondeterministic polynomial time, or polynomial-time verification in the standard verifier definition.
- **NP problems are always harder to solve than P problems.** Not established: whether a separation exists is the central open question.
- **A fast AI output is proof of P = NP.** Incorrect: examples do not establish a universal polynomial-time guarantee.
- **P ≠ NP means every problem is impossible to solve.** Incorrect: it concerns worst-case polynomial time and does not prohibit finite or exponential solutions.
- **Quantum algorithms automatically resolve P versus NP.** Not established. Quantum complexity is another model and may not prove a classical P/NP result.
- **The Clay problem is answered by an NP-complete benchmark.** No: solving or defeating one instance does not establish a theorem over all inputs.

## Reproducible experiment template

For bounded experiments, document:

1. the exact problem and instance generator;
2. input and certificate formats;
3. machine and compiler specifications;
4. worst-case and average runtimes;
5. memory use;
6. random seeds;
7. timeout conditions;
8. independent verification of returned certificates;
9. source code and raw output;
10. the distinction between experiment and theorem.

A successful experiment can provide evidence, but it cannot prove P = NP or P ≠ NP.

## Ethical and societal considerations

- Security systems may require redesign if P = NP produces practical algorithms.
- A P ≠ NP proof could support stronger arguments for cryptographic and authentication assumptions.
- Claims should distinguish theoretical results from deployed security guarantees.
- Independent review is needed before academic or economic decisions rely on the result.
- Open publication and reproducible verification help prevent premature certainty.

## Human decisions that remain

Humans must decide:

- which formal machine model and conventions apply;
- whether a candidate proof closes every logical gap;
- whether a proposed algorithm is truly polynomial for all inputs;
- how to communicate the result without overstating applications;
- whether independent experts can reproduce or verify the work;
- how practical, cryptographic, and scientific consequences should be interpreted.

## References

### Primary institutional reference

- [Clay Mathematics Institute — P versus NP](https://www.claymath.org/millennium/p-vs-np/)

### Community and computational reference

- [sandbox-quantum/switch](https://github.com/sandbox-quantum/switch)

Record the exact source, version, and access date when using the Switch repository or any implementation as evidence. A repository or benchmark is supporting material, not a replacement for a peer-reviewed mathematical proof.

### Foundational topics to study

- Cook, Stephen A. — the Cook–Levin theorem and NP-completeness.
- Karp, Richard M. — foundational NP-complete problem reductions.
- Arora and Barak — *Computational Complexity: A Modern Approach*.
- Sipser — *Introduction to the Theory of Computation*.
- Goldreich — *Computational Complexity: A Conceptual Perspective*.

## Related repository files

- [`README.md`](./README.md)
- [`ai_grand_challenges_21st_century.md`](./ai_grand_challenges_21st_century.md)
- [`ai_grand_challenges_22nd_century_and_recommended_solutions.md`](./ai_grand_challenges_22nd_century_and_recommended_solutions.md)
- [`near_term_research_frontiers.md`](./near_term_research_frontiers.md)
- [`../../reproducibility.md`](../../reproducibility.md)
