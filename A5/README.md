# A5 – Reflect (Group 21, Structures)

> **Group:** STR_26_21 · **Focus area:** Structures · **Role:** Analysts
> **Members:** `[Jan Herzog - s263326]`, `[Nora Nemes - s263543]`, `[Name 3]`
> **Building / report:** Building 308 – Report `26-09-D-STR`

---

## Overview of our deliveries (A1–A5)

| Assignment | Topic | Outcome | Link |
|---|---|---|---|
| A1 – Model | Identify issues in the model/report | Collection of structural issues (e.g. beams in the auditorium, columns in Zone 1) 
| A2 – Use case | Claim, use case and tool idea | Claim: *SLS (deflection, vibration) governs the CLT slab design, not ULS* + BPMN diagrams 
| A3 – Teach | Tutorial for our peers 
| A4 – Tool | IfcOpenShell tool | `clt_slab_checks`: ULS/SLS check of all CLT slabs from the IFC 
| A5 – Reflect | This reflection 

---

## 1. (Individual) Learning experience

### 1.1 `[Jan]`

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

### 1.2 `[Nora]`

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

### 1.3 `[Gabriel]`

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

### 2.1 `[Jan]`

- **Did the course process help me answer or define questions I might need later for my thesis?**
  `[...]`
- **Would I have preferred less choice in the use cases?**
  `[...]`
- **Was the number of tools OK? More or fewer – and which would I leave out?**
  `[e.g. Blender/Bonsai, IfcOpenShell, Speckle, IDS ... – keep / drop because ...]`

### 2.2 `[Nora]`

- **Thesis questions:** `[...]`
- **Less choice in use cases?** `[...]`
- **Number of tools:** `[...]`

### 2.3 `[Gabriel]`

- **Thesis questions:** `[...]`
- **Less choice in use cases?** `[...]`
- **Number of tools:** `[...]`

---

## 3. (Group) Summary of the feedback we received

**Reviewed by:** `[TA]`

The tool addressed the use case we identified.

**Overall takeaway:**
`[Getting to know the VS Code interface and started programming with python and the connection with vs code]`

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

**Assessment:** `[Did it fully answer the use case? What is missing – e.g. fire safety check, Span from IFC geometry, supports not modelled (no IfcStructural* objects), No roof uplift, local wind zones, point loads, notches or connections]`

### 4.2 Which Advanced Building Design stage does the tool work in?

| Stage | Applicable? | 
|---|---|---|
| A | `[no]` | 
| B | `[yes]` | 
| C | `[yes]` | 
| D | `[yes]` | 

---

## 5. (Individual) Future for advanced use of OpenBIM

| | Thesis: likely to use OpenBIM tools? | Professional life (next 10 years)? |
|---|---|---|
| `[Jan]` | `[yes]` | `[maybe]` |
| `[Nora]` | `[yes]` | `[maybe]` |
| `[Gabriel]` | `[yes]` | `[maybe]` |

---

## 6. (Individual) Wrap-up A1–A5

<!-- Conclude the journey: from finding issues (A1) to defining a claim (A2),
teaching (A3), building a tool (A4) and reflecting (A5). ~100–150 words each. -->

### 6.1 `[Jan]`
`[...]`

### 6.2 `[Nora]`
`[...]`

### 6.3 `[Gabriel]`
`[...]`

