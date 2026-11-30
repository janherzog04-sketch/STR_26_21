# A5 – Reflect (Group 21, Structures)

> **Group:** STR_26_21 · **Focus area:** Structures · **Role:** Analysts
> **Members:** `[Name 1]`, `[Name 2]`, `[Name 3]`
> **Building / report:** Building 308 – Report `26-09-D-STR`

<!--
HOW TO USE THIS TEMPLATE
- Replace everything in [square brackets] and delete the guidance comments.
- Sections 1–2 and 5–6 are INDIVIDUAL (one subsection per person).
- Sections 3–4 are written AS A GROUP.
- Do NOT upload the Skylab / Building 308 IFC model to GitHub.
-->

## Contents

1. [Overview of our deliveries (A1–A5)](#overview-of-our-deliveries-a1a5)
2. [Individual reflections: learning experience](#1-individual-learning-experience)
3. [Individual reflections: process of developing the tutorial](#2-individual-process-of-developing-the-tutorial)
4. [Group: summary of the feedback we received](#3-group-summary-of-the-feedback-we-received)
5. [Group: our tool and Advanced Building Design](#4-group-our-tool-and-advanced-building-design)
6. [Individual: future use of OpenBIM](#5-individual-future-use-of-openbim)
7. [Individual: wrap-up A1–A5](#6-individual-wrap-up-a1a5)

---

## Overview of our deliveries (A1–A5)

| Assignment | Topic | Outcome | Link |
|---|---|---|---|
| A1 – Model | Identify issues in the model/report | Collection of structural issues (e.g. beams in the auditorium, columns in Zone 1) | [A1/README.md](../A1/README.md) |
| A2 – Use case | Claim, use case and tool idea | Claim: *SLS (deflection, vibration) governs the CLT slab design, not ULS* + BPMN diagrams | [A2/README.md](../A2/README.md) |
| A3 – Teach | Tutorial for our peers | `[Tutorial title, 5–10 words]` | [A3/](../A3/) |
| A4 – Tool | IfcOpenShell tool | `clt_slab_checks`: ULS/SLS check of all CLT slabs from the IFC | [A4/README.md](../A4/README.md) |
| A5 – Reflect | This reflection | – | this file |

---

## 1. (Individual) Learning experience

<!-- For each person: the concept you focused on, your level at the start and at
the end (use the role levels 1–3 from the course), what you still need to learn,
and how you might use OpenBIM in the future. ~150–250 words each. -->

### 1.1 `[Name 1]`

**Concept I focused on:** `[e.g. extracting slab geometry and material layers from IFC with IfcOpenShell]`

| | Level (1–3) | Short justification |
|---|---|---|
| Beginning of course | `[ ]` | `[e.g. never used IfcOpenShell, little Python]` |
| End of course | `[ ]` | `[e.g. can write a script that reads, filters and evaluates IFC elements]` |

**What I learnt:**
`[...]`

**What I still need to learn:**
- `[...]`
- `[...]`

**How I might use OpenBIM in the future:**
`[...]`

### 1.2 `[Name 2]`

**Concept I focused on:** `[...]`

| | Level (1–3) | Short justification |
|---|---|---|
| Beginning of course | `[ ]` | `[...]` |
| End of course | `[ ]` | `[...]` |

**What I learnt:**
`[...]`

**What I still need to learn:**
- `[...]`

**How I might use OpenBIM in the future:**
`[...]`

### 1.3 `[Name 3]`

**Concept I focused on:** `[...]`

| | Level (1–3) | Short justification |
|---|---|---|
| Beginning of course | `[ ]` | `[...]` |
| End of course | `[ ]` | `[...]` |

**What I learnt:**
`[...]`

**What I still need to learn:**
- `[...]`

**How I might use OpenBIM in the future:**
`[...]`

---

## 2. (Individual) Process of developing the tutorial

<!-- Answer the three course questions for each person. -->

### 2.1 `[Name 1]`

- **Did the course process help me answer or define questions I might need later for my thesis?**
  `[...]`
- **Would I have preferred less choice in the use cases?**
  `[...]`
- **Was the number of tools OK? More or fewer – and which would I leave out?**
  `[e.g. Blender/Bonsai, IfcOpenShell, Speckle, IDS ... – keep / drop because ...]`

### 2.2 `[Name 2]`

- **Thesis questions:** `[...]`
- **Less choice in use cases?** `[...]`
- **Number of tools:** `[...]`

### 2.3 `[Name 3]`

- **Thesis questions:** `[...]`
- **Less choice in use cases?** `[...]`
- **Number of tools:** `[...]`

---

## 3. (Group) Summary of the feedback we received

<!-- Summarise the peer feedback on the A3 tutorial (and the A4 tool presentation).
Name the reviewing groups. Say what you changed / would change because of it. -->

**Reviewed by:** `[Group XX]`, `[Group YY]`

| Feedback point | From | Our response / change |
|---|---|---|
| `[e.g. installation steps unclear]` | `[Group XX]` | `[e.g. added requirements.txt and settings.py instructions]` |
| `[...]` | `[...]` | `[...]` |
| `[...]` | `[...]` | `[...]` |

**Overall takeaway:**
`[2–4 sentences]`

---

## 4. (Group) Our tool and Advanced Building Design

### 4.1 Did the tool address the use case we identified?

**Use case (from A2):** Automatically check the report claim that, for the CLT floor slabs
of Building 308, the serviceability limit state (deflection, vibration) governs the
slab thickness rather than the ultimate limit state (bending, shear).

**Result (A4 run, `A4/clt_slab_checks/results/`):**

- Slabs found / assessed: **76 / 76**
- SLS governs: **76 of 76** → *claim confirmed*
- Example: KLH5/140TL, span ≈ 3.2 m → ULS ≈ 29 % (bending), SLS ≈ 76 % (final deflection 6.7 mm vs. limit 8.9 mm)

**Assessment:** `[Did it fully answer the use case? What is missing – e.g. vibration check,
load assumptions not in IFC, manual inputs, limits of the model?]`

### 4.2 Which Advanced Building Design stage does the tool work in?

| Stage | Applicable? | Why |
|---|---|---|
| A | `[yes/no]` | `[...]` |
| B | `[yes/no]` | `[...]` |
| C | `[yes/no]` | `[...]` |
| D | `[yes/no]` | `[...]` |

<!-- Hint: the tool needs slab type, layers/thickness and spans in the model,
so it is most useful once a structural model with these properties exists. -->

---

## 5. (Individual) Future for advanced use of OpenBIM

| | Thesis: likely to use OpenBIM tools? | Professional life (next 10 years)? |
|---|---|---|
| `[Name 1]` | `[yes/no – why]` | `[yes/no – why]` |
| `[Name 2]` | `[yes/no – why]` | `[yes/no – why]` |
| `[Name 3]` | `[yes/no – why]` | `[yes/no – why]` |

---

## 6. (Individual) Wrap-up A1–A5

<!-- Conclude the journey: from finding issues (A1) to defining a claim (A2),
teaching (A3), building a tool (A4) and reflecting (A5). ~100–150 words each. -->

### 6.1 `[Name 1]`
`[...]`

### 6.2 `[Name 2]`
`[...]`

### 6.3 `[Name 3]`
`[...]`

---

## Submission checklist

- [ ] This file is at `A5/README.md` in the repository
- [ ] Root `README.md` links to A3, A4 and A5 (A1–A2 optional)
- [ ] No Skylab / Building 308 IFC file in the repository
- [ ] Link to the GitHub report uploaded on DTU Learn
