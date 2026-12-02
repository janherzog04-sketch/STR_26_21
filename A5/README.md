# A5 – Reflect (Group 21, Structures)

> **Group:** STR_26_21 · **Focus area:** Structures · **Role:** Analysts
> **Members:** `[Jan Herzog - s263326]`, `[Nora Nemes - s263543]`, `[Gabriel Hernandez - s262063]`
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

**Concept I focused on:** `[group organization; Extracting Geometry from IFC; connect Github with VS Code]`

| | Level (1–3) | Short justification |
|---|---|---|
| Beginning of course | `[ ]` | `[never used IfcOpenShell, little Python]` |
| End of course | `[ ]` | `[able to write a script that reads, filters and evaluates IFC elements]` |

**What I learnt:**
`[Github, VS Code, Python]`

**What I still need to learn:**
- `[How BIM is actually applied in practice]`

**How I might use OpenBIM in the future:**
`[Get more in contact with the BIM colleagues at work]`

### 1.2 `[Nora]`

**Concept I focused on:** `[SLS check, data collection of results]`

| | Level (1–3) | Short justification |
|---|---|---|
| Beginning of course | `[1]` | `[had some experience with BIM, but never used IfcOpenShell, little Python]` |
| End of course | `[2]` | `[able to filter and evaluate IFC elements, can orientate with IfcOpenShell]` |

**What I learnt:**
`[How Github works, analysing IFC models using Python]`

**What I still need to learn:**
- `[How to apply the analysis made, in a workflow in practice]`

**How I might use OpenBIM in the future:**
`[Future projects]`

### 1.3 `[Gabriel]`

**Concept I focused on:** `[IFC data extraction, teamwork with GitHub, ULS check]`

| | Level (1–3) | Short justification |
|---|---|---|
| Beginning of course | `[ ]` | `[My limited experience with BIM was mostly in modelling. This was my first time working with IFC files and extracting information from a model.]` |
| End of course | `[ ]` | `[I could use Python and IfcOpenShell to find elements, read their properties and use that information in simple checks.]` |

**What I learnt:**
`[connecting VS Code to GitHub and filtering IFC elements and extracting properties with Python and IfcOpenShell]`

**What I still need to learn:**
- `[Working with IFC exports from different programs]`

**How I might use OpenBIM in the future:**
`[Using model data for structural checks]`

---

## 2. (Individual) Process of developing the tutorial

### 2.1 `[Jan]`

- **Did the course process help me answer or define questions I might need later for my thesis?**
  `[Probably not, want to focus on structural engineering]`
- **Would I have preferred less choice in the use cases?**
  `[No, the freedom was fine!]`
- **Was the number of tools OK? More or fewer – and which would I leave out?**
  `[it were a lot of tools - but it was fine for just getting the know the concept from each tool]`

### 2.2 `[Nora]`

- **Thesis questions:** `[The course process did not help me regarding my future thesis topic, but I can see a possibility of it being included in some ways.]`
- **Less choice in use cases?** `[The freedom to choose was great, because I could apply the knowledge on my field of interest.]`
- **Number of tools:** `[Was great, wish we could get into them a little more deeper rather then only understanding the concept]`

### 2.3 `[Gabriel]`

- **Thesis questions:** `[Possible topic: automated structural checks using BIM data]`
- **Less choice in use cases?** `[No, liked the freedom to choose]`
- **Number of tools:** `[Manageable, would like more IfcOpenShell practice]`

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
teaching (A3), building a tool (A4) and reflecting (A5).  -->

### 6.1 `[Jan]`
`[The first two assignments were rather chill; it was also clear what to do;
third assignment was a bit unclear what to do;
the actual building of the tool was fun]`

### 6.2 `[Nora]`
`[The journey of all the assignments were very smooth and straightforward. All the assignments were building on each other, so the sequence was great to lead us to our final result. We managed to build up our tool from an idea to a fully operational code.]`

### 6.3 `[Gabriel]`
`[The first two assignments were straightforward and easy to follow. The tutorial helped us explain how to use GitHub with VS Code. I liked the idea of building a tool as a team, especially working together through GitHub. I would have liked more practice extracting information from IFC models.]`

