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

---

## Stage 1, Step 1: Set up the Python environment (2026-12-06)

Stage 1 builds a simulated customer environment (mock SAP / WMS / TMS). That means writing code for the first time, so the first job is a clean Python setup.

### What I did

1. Installed Python 3.12 from python.org (ticked "Add python.exe to PATH").
2. Created a virtual environment and activated it:

```powershell
python --version                  # check Python is installed
python -m venv .venv              # create a virtual environment in the .venv folder
.venv\Scripts\Activate.ps1        # activate it; the prompt now starts with (.venv)
```

3. Created `.gitignore` and `requirements.txt`, then installed the dependencies:

```powershell
pip install -r requirements.txt   # install everything listed in requirements.txt
pip list                          # see what's installed
```

### Troubleshooting: activation failed on Windows

Running `.venv\Scripts\Activate.ps1` in PowerShell failed with `CouldNotAutoLoadModule`.
Fix used: in VS Code press Ctrl + Shift + P, run **Python: Select Interpreter**, and choose the one under `.venv`.
Then open a new terminal (Terminal → New Terminal); VS Code activates the venv automatically and the prompt starts with `(.venv)`.
(Alternative if scripts are blocked: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.)

### What each item is for

| Item | Purpose | Why it's needed |
|---|---|---|
| `.venv/` | Virtual environment: a private copy of Python and libraries for this project only | Different projects need different library versions; a venv keeps them from clashing |
| `.gitignore` | Lists files Git should ignore | `.venv/` is large and machine-specific; `.env` holds secrets. Neither belongs on GitHub |
| `requirements.txt` | List of libraries the project needs | Anyone can recreate the environment with one command |
| FastAPI | Python library for building web APIs | Used to simulate SAP's interfaces |
| Uvicorn | Server that runs a FastAPI app | FastAPI defines the API; Uvicorn makes it reachable at a URL |

### Concepts

- **Library / package**: code written by others that I can reuse. `pip` is Python's tool for installing them.
- **Virtual environment**: an isolated "box" for a project's libraries. Activate it every time you open a new terminal.
- **API**: a defined way for one program to ask another for data, e.g. "give me material 100234".
- **`>=` in requirements.txt**: "this version or newer".

### Commit

```bash
git add .
git commit -m "Set up Python environment and gitignore"
git push
```

`git status` before committing should **not** list `.venv/`. If it does, `.gitignore` is not working.

---

## Stage 1, Step 2: First mock SAP service (2026-12-06)

### What I did

1. Created a folder `mock_sap/` in the project root.
2. Created the file `mock_sap/main.py` with a small FastAPI app that returns three sample materials.
3. Started it and opened it in the browser:

```powershell
uvicorn mock_sap.main:app --reload
```

| URL | What it returns |
|---|---|
| http://127.0.0.1:8000/ | Health check: is the service running? |
| http://127.0.0.1:8000/materials | All materials |
| http://127.0.0.1:8000/materials/100002 | One material |
| http://127.0.0.1:8000/materials/999 | 404 error: material doesn't exist |
| http://127.0.0.1:8000/docs | Interactive API documentation, generated automatically by FastAPI |

Stop the server with Ctrl + C in the terminal.

### What each item is for

| Item | Purpose |
|---|---|
| `mock_sap/` | Folder for everything that simulates SAP. WMS and TMS will get their own folders later |
| `mock_sap/main.py` | The code of the mock SAP service |
| `uvicorn mock_sap.main:app` | "Run the object called `app` inside `mock_sap/main.py`" |
| `--reload` | Restart automatically when I save the file, handy while developing |

### Reading the code

- `app = FastAPI(...)` creates the web application.
- `MATERIALS = [...]` is a list of dictionaries: sample data held in memory. It resets on every restart; a database comes later.
- `@app.get("/materials")` is a **decorator**: it says "when someone requests GET /materials, run the function below".
- `{product}` in the path is a **path parameter**: whatever is in the URL is passed to the function.
- `HTTPException(status_code=404)` returns a "not found" error, the same way a real API does.

### Why SAP field names

The fields `Product`, `ProductType`, `BaseUnit`, `ProductGroup` match SAP's standard `API_PRODUCT_SRV` service,
which maps to the standard table `MARA` (fields `MATNR`, `MTART`, `MEINS`, `MATKL`). The description comes from table `MAKT`.
Using real SAP names means the Agent is built against a realistic interface, and switching to a real SAP later would mostly mean changing the URL.

### Concepts

- **Server**: a program that waits for requests and sends responses.
- **Endpoint**: one URL + method the server responds to, e.g. `GET /materials`.
- **HTTP methods**: `GET` reads data, `POST` creates, `PUT`/`PATCH` updates, `DELETE` removes.
- **Status codes**: `200` OK, `404` not found, `500` server error.
- **JSON**: the text format the API returns; looks like Python dictionaries.
- **localhost / 127.0.0.1**: "this computer". Port `8000` is the "door" the server listens on.

### Commit

```bash
git add .
git commit -m "Add first mock SAP material master service"
git push
```

---

## Stage 1, Step 3: Build a mini SAP database with dirty data (2026-12-06)

### What I did

1. Created `mock_sap/seed_data.py`, a script that builds a SQLite database `mock_sap/sap.db` with three SAP standard tables and sample data.
2. Ran it from the project root:

```powershell
python mock_sap/seed_data.py
```

3. Added `*.db` to `.gitignore`, because the database is generated by the script and can always be recreated.
4. Opened `sap.db` in VS Code with the **SQLite Viewer** extension to look at the tables.

### The three tables

| Table | What it stores | Key fields |
|---|---|---|
| `MARA` | General data, one row per material | `MATNR` material number, `MTART` material type, `MATKL` material group, `MEINS` unit |
| `MAKT` | Descriptions, one row per material per language | `SPRAS` language (E/S), `MAKTX` description |
| `MARD` | Stock per plant and storage location | `WERKS` plant, `LGORT` storage location, `LABST` stock |

These are real SAP table and field names. The pilot site is modelled as plant `AR01` (Buenos Aires hub), with storage location `0001` (main store) and `0099` (returns area).

### Dirty data planted on purpose

| Problem | Example | Why it matters later |
|---|---|---|
| Duplicate materials | `100101` is the same gate valve as `100001` | The Agent must find the right one, and Stage 6 governance must flag duplicates |
| Inconsistent descriptions | `GATE VALVE 2IN CL150` vs. `VALVE GATE 2" 150#` | Plain text search fails; needs smarter matching |
| Spanish-only description | `100102` | Argentine site: matching must handle both languages |
| Vague description | `100103` is just "VALVE" | Low confidence → human validation |
| Wrong group / unit | `100103` in `MISC`, unit `PC` | Data quality checks |
| Missing data | `100104` has no group and no description | Some items can't be matched at all |
| Negative stock | `100104` has stock −4 | Sign of postings out of sync; Stage 6 reconciliation |

### Concepts

- **Database**: an organised store of data in tables, queryable with SQL.
- **SQLite**: a database that is just one file, built into Python. No installation needed. PostgreSQL may replace it later.
- **Table / row / column**: like a spreadsheet sheet, a line, and a column.
- **Primary key**: the column(s) that uniquely identify a row, e.g. `MATNR` in `MARA`.
- **Foreign key** (`REFERENCES`): links a row to another table, e.g. `MAKT.MATNR` points to `MARA.MATNR`.
- **Seed script**: a script that fills a database with starting data. Running it again resets the data.
- **Master data**: slow-changing reference data (what a material *is*), as opposed to transactional data (what *happened* to it).

### Commit

```bash
git status          # sap.db should NOT be listed
git add .
git commit -m "Add mini SAP database with MARA, MAKT, MARD and dirty data"
git push
```
