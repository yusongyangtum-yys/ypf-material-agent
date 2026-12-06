# Learning Log: Building a Project from Scratch

Each step records three things: what I did, why, and the concepts I learned.

---

## Step 1: Create an empty folder and initialise Git (2026-12-06)

### What I did

```bash
mkdir ypf-material-agent      # 1. create the project folder
cd ypf-material-agent         # 2. move into it
git init -b main              # 3. let Git track this folder; main branch is called "main"
mkdir docs                    # 4. create a folder for documents
```

Then created two files by hand in VS Code: `README.md` and `docs/learning-log.md` (this file).
Note: `mkdir` only creates folders. Files are created separately.

### What each item is for

| Item | Purpose | Why it's needed |
|---|---|---|
| `ypf-material-agent/` | Project root; everything lives inside | One project, one folder. Lowercase with hyphens is the GitHub convention |
| `.git/` (hidden) | Git's "filing cabinet" that stores the full change history | Needed to go back in time and push to GitHub. **Never edit it by hand** |
| `README.md` | The project's front page | GitHub shows it first when someone opens the repo |
| `docs/` | All documentation | Keeps docs separate from code, which will get its own folders later |
| `docs/learning-log.md` | Learning notes | Records what I did at each step and why |

### Concepts

- **Git**: version control. Think of it as save points on a timeline. Each save point is a **commit**.
- **GitHub**: a website that hosts Git repositories so others can see them.
- **`.md` files**: Markdown, plain text where `#` makes a heading and `|` makes a table. GitHub renders it nicely.
- **Why not create many folders up front**: folders are created when there is something to put in them. Git doesn't even track empty folders.

### First commit

```bash
git config --global user.name "Your Name"           # one-time setup: who is committing
git config --global user.email "your-github-email"  # use the email of your GitHub account
git add .                                           # stage all changes
git commit -m "Initialize project with README and learning log"   # save
git log --oneline                                   # view history
```

---

## Step 2: Write the customer requirements document (2026-12-06)

### What I did

Created `docs/01-requirements.md`, turning the YPF challenge text into a structured requirements breakdown.

### Why the `01-` prefix

More documents will follow (architecture, pilot plan, risk register). Numbering keeps them in reading order.

### Why documents before code

An FDE's first skill is turning a vague request into a scope that can be accepted or rejected.
Deciding what to build, what not to build and how success is measured keeps the code on track.

### Concepts

- **Integration boundary**: who is responsible for what between our system and the customer's systems, and which interfaces exchange data.
- **Hard constraint**: a non-negotiable customer requirement, e.g. offline support, no replacement of existing systems.
- **Pilot**: validate the solution in a small scope first, then scale. The smaller the scope, the easier it is to succeed.
- **KPI**: a number that measures success. A KPI without a target can't be used for acceptance.
- **Assumption**: something not in the source that I added myself. Mark it clearly so it gets confirmed with the customer.

### Commit

```bash
git add .
git commit -m "Add customer requirements breakdown"
```

---

## Step 3: Draw process and system boundary diagrams (2026-12-06)

### What I did

Created `docs/02-process-and-architecture.md` with three Mermaid diagrams: current process, target process, system boundaries.

### What Mermaid is

A syntax for drawing diagrams with text. Inside Markdown, a code block starting with ```` ```mermaid ```` is rendered by GitHub as a diagram.
Diagrams are versioned by Git like any text; changing a box means changing one line.

Basic syntax:

| Syntax | Meaning |
|---|---|
| `flowchart TD` | Flowchart, top to bottom (TD = Top Down); `LR` is left to right |
| `A["text"]` | A box; `A` is its ID |
| `B{"text"}` | A diamond, i.e. a decision |
| `A --> B` | Arrow from A to B |
| `A -- "yes" --> B` | Labelled arrow |
| `A -.-> B` | Dotted arrow |
| `subgraph name ... end` | Group boxes together |
| `classDef` / `class` | Colour boxes |

### Why these three diagrams

- **Current process**: lets the customer confirm "yes, this is how we work today" and highlights pain points.
- **Target process**: shows which steps change and where humans step in.
- **System boundaries**: what we build vs. what the customer already has, and whether each connection reads or writes. This is the most important diagram when aligning with customer IT.

### Previewing Mermaid in VS Code

The built-in preview doesn't render Mermaid. Install the extension **Markdown Preview Mermaid Support**, then press Ctrl + Shift + V.

### Commit

```bash
git add .
git commit -m "Add process flows and system boundary diagrams"
```

---

## Step 3.5: Revise existing documents after a design question (2026-12-06)

### Trigger

Question: if the site is offline, the cloud LLM can't be reached. How can the Agent still work?

### What I did

- Added an "Offline operation: layered degradation" section to `02-process-and-architecture.md`.
- Added two KPIs to `01-requirements.md`: offline identification coverage and pending queue turnaround.

### Concepts

- **Graceful degradation**: when conditions get worse, the system falls back to what it can still do instead of stopping completely.
- **Queue**: tasks that can't be done now wait in line until conditions allow.
- **Documents evolve**: revisiting the design when a new problem appears is normal. Git records exactly what changed.

### New command: see what changed

```bash
git diff            # show uncommitted changes: green added, red removed; press q to exit
git add .
git commit -m "Add offline degradation design and offline KPIs"
```

---

## Stage 0 summary

### Deliverables

| File | Question it answers |
|---|---|
| `README.md` | What is this project and how far along is it |
| `docs/01-requirements.md` | Where the customer hurts, what we build and don't build, how success is measured |
| `docs/02-process-and-architecture.md` | How the process changes, how we split work with customer systems, what happens offline |

### Skills learned

1. Start from an empty folder and manage the project with Git.
2. Save with `git add` + `git commit`, view history with `git log`, view changes with `git diff`.
3. Write documents in Markdown and diagrams in Mermaid.
4. FDE thinking: turn requirements into an acceptable scope, separate customer facts from my own assumptions, narrow the pilot.
5. When a new problem (offline) appears, go back and fix the design.

### Interview pitch

"I treated YPF's public challenge as a customer. I started with a requirements breakdown and narrowed the pilot
to inbound returns at one logistics hub, without replacing SAP, WMS or TMS. Because the site is often offline,
I designed layered identification that degrades gracefully, and split the KPIs into offline coverage and final accuracy once online."

---

## Step 4: Push to GitHub

### Concepts

- **Local repository**: the Git repository on my computer.
- **Remote repository**: the copy on GitHub.
- **origin**: the default short name for the remote's URL.
- **push**: upload local commits to the remote.

### Commands

```bash
git remote add origin https://github.com/<your-username>/ypf-material-agent.git   # tell Git where the remote is (once)
git remote -v                       # check the URL
git push -u origin main             # first push; -u lets later pushes be just "git push"
```

After each change from then on: `git add .` → `git commit -m "message"` → `git push`.

---

## Step 5: Translate all files to English (2026-12-06)

### Why

The repository is public and linked from an English CV, so reviewers should be able to read every file.
From now on, every file in the repository is written in English.

### Commit

```bash
git add .
git commit -m "Translate all documents to English"
git push
```
