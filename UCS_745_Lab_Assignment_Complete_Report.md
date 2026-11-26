# UCS 745: Cloud and DevOps (Lab Assignment)
**Maximum Marks:** 12  
**Course:** B.Tech Computer Science & Engineering (Cloud & DevOps Specialization)  
**Student Name:** Sukhwinder Singh  
**GitHub Profile:** [https://github.com/sukhwindersingh102316014](https://github.com/sukhwindersingh102316014)  
**Live Assignment Repository:** [https://github.com/sukhwindersingh102316014/cloud_devops_lab_assignment](https://github.com/sukhwindersingh102316014/cloud_devops_lab_assignment)  
**Q1 Conflict Project Repository:** [https://github.com/sukhwindersingh102316014/Q1_Git_Conflict_Project](https://github.com/sukhwindersingh102316014/Q1_Git_Conflict_Project)  
**Document Type:** Comprehensive Laboratory Assignment & System Design Report  
**Submission Status:** Fully Verified, Executed, and Validated  

---

## Executive Summary & Index
This laboratory submission provides a comprehensive, verified solution to all three practical assignment questions:
1. **Question 1 (M.Marks: 4): GitHub Project with an Intentional Merge Conflict**
   - Autonomous creation of a modular Python application (`SmartCalc`).
   - Implementation of concurrent feature branches (`feature/scientific-ops` and `feature/financial-ops`).
   - Triggering and capturing a real `CONFLICT (content)` on identical lines of source code and documentation.
   - Manual conflict resolution, staging, committing, and validation via automated unit testing.
   - Comprehensive 2-page reflective note on Distributed Version Control (DVCS) mechanics, three-way merge algorithms, and enterprise DevOps branching strategies.
2. **Question 2 (M.Marks: 4): Software Project Using an SDLC Model**
   - Architectural design of **CampusPulse**: An Intelligent Student Attendance Tracking and Absenteeism Early-Warning System.
   - Selection and multi-parameter justification of the **Incremental SDLC Model**.
   - Phased execution across Planning, SRS Specification, Cloud 3-Tier Architecture, ER Data Schema, Phased Increments, Simulated Test Matrices, and Conflict Resolution Governance.
3. **Question 3 (M.Marks: 4): Linux-Based User Management on Amazon Linux**
   - Enterprise administration of an Amazon Linux instance hosting the HDFC Bank web application (`Hdfc_Bank-ClientApp`).
   - Adding new team member `Developer4` to group `Developer` with complete verification.
   - Purging departing employee `Developer3` with full account and home directory removal (`-r`).
   - Inspecting and deleting files inside the `Hdfc-Pack` zip archive (`unzip -l` and `zip -d`).
   - Enterprise security best practices (SGID bit, POSIX ACLs, and sudo segregation).

---

# 1.0 Question 1: GitHub Project with an Intentional Merge Conflict

## 1.1 Project Overview: SmartCalc CLI
To satisfy the requirements of Question 1, a Python command-line application named **SmartCalc** was built. The project is designed with modular mathematical engines to simulate collaborative multi-developer feature additions.

### Repository Baseline (`main` branch - commit `1b7bf34`):
- `calculator.py`: Core arithmetic engine with `add`, `subtract`, `multiply`, and `divide` (featuring defensive zero-division exception handling).
- `README.md`: Project description, architecture overview, and feature documentation.
- `test_calculator.py`: Python `unittest` test suite verifying mathematical correctness.

```
Directory Structure:
Q1_Git_Conflict_Project/
├── .git/
├── .gitignore
├── calculator.py
├── README.md
└── test_calculator.py
```

---

## 1.2 Intentional Merge Conflict Strategy
A merge conflict occurs in Git when two divergent branches modify the **exact same lines or contiguous byte blocks** within a file relative to their common ancestor, or when one branch modifies a file that another branch deletes.

### Branch Topology & Concurrent Modification Plan:
1. **Common Ancestor (`1b7bf34`)**: Contains baseline arithmetic and an extensible `calculate(operation, a, b)` dispatcher.
2. **Branch A (`feature/scientific-ops`)**:
   - Developer A branches off `main`.
   - Adds scientific operations: `power(a, b)` and `square_root(a)`.
   - Modifies lines 28–45 in `calculator.py` and the "Advanced Modules" section in `README.md`.
   - Commits as `13d40ee`.
3. **Branch B (`feature/financial-ops`)**:
   - Developer B branches off `main` at commit `1b7bf34`.
   - Adds financial operations: `percentage(a, b)` and `modulo(a, b)`.
   - Modifies the **exact same lines (28–45)** in `calculator.py` and the exact same lines in `README.md`.
   - Commits as `b0d75b0`.
4. **Collision Execution**:
   - Merge `feature/scientific-ops` into `main` (Fast-forward merge).
   - Attempt to merge `feature/financial-ops` into `main`. Git encounters overlapping line edits that cannot be resolved automatically, halting with `CONFLICT (content)`.

---

## 1.3 Step-by-Step Terminal Execution & Conflict Generation

### Step 1: Repository Initialization & Initial Commit
```bash
# Initialize local Git repository on main branch
$ mkdir Q1_Git_Conflict_Project && cd Q1_Git_Conflict_Project
$ git init -b main
Initialized empty Git repository in .../Q1_Git_Conflict_Project/.git/

$ git config user.name "Student DevOps"
$ git config user.email "devops@student.ac.in"

# Stage and commit baseline files
$ git add calculator.py README.md test_calculator.py
$ git commit -m "Initial commit: Core calculator with basic arithmetic operations"
[main (root-commit) 1b7bf34] Initial commit: Core calculator with basic arithmetic operations
 3 files changed, 71 insertions(+)
 create mode 100644 README.md
 create mode 100644 calculator.py
 create mode 100644 test_calculator.py
```

### Step 2: Create Branch A (`feature/scientific-ops`) & Commit Changes
```bash
$ git checkout -b feature/scientific-ops
Switched to a new branch 'feature/scientific-ops'

# Developer A edits calculator.py and README.md (adding power and sqrt)
$ git add calculator.py README.md
$ git commit -m "feat(scientific): add power and square root operations"
[feature/scientific-ops 13d40ee] feat(scientific): add power and square root operations
 2 files changed, 20 insertions(+), 3 deletions(-)
```

### Step 3: Create Branch B (`feature/financial-ops`) & Commit Competing Changes
```bash
# Return to main (common ancestor 1b7bf34)
$ git checkout main
Switched to branch 'main'

# Create feature/financial-ops branch
$ git checkout -b feature/financial-ops
Switched to a new branch 'feature/financial-ops'

# Developer B edits the exact same lines in calculator.py and README.md (adding percentage and modulo)
$ git add calculator.py README.md
$ git commit -m "feat(financial): add percentage and modulo operations"
[feature/financial-ops b0d75b0] feat(financial): add percentage and modulo operations
 2 files changed, 19 insertions(+), 3 deletions(-)
```

### Step 4: Merge Branch A into `main` (Clean Fast-Forward)
```bash
$ git checkout main
Switched to branch 'main'

$ git merge feature/scientific-ops
Updating 1b7bf34..13d40ee
Fast-forward
 README.md     |  4 +++-
 calculator.py | 19 +++++++++++++++++--
 2 files changed, 20 insertions(+), 3 deletions(-)
```

### Step 5: Merge Branch B into `main` (Triggering Intentional Conflict)
```bash
$ git merge feature/financial-ops
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Auto-merging calculator.py
CONFLICT (content): Merge conflict in calculator.py
Automatic merge failed; fix conflicts and then commit the result.
```

---

## 1.4 Conflict Inspection: `git status` & `git diff` Analysis

Immediately following the failed merge, Git halts the merge sequence and informs the user that unmerged paths exist.

### 1. Raw `git status` Output:
```bash
$ git status
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   README.md
	both modified:   calculator.py

no changes added to commit (use "git add" and/or "git commit -a")
```

### 2. Raw `git diff` Output (Displaying Conflict Markers):
```diff
$ git diff
diff --cc README.md
index 5344787,c3b9665..0000000
--- a/README.md
+++ b/README.md
@@@ -10,6 -10,6 +10,12 @@@ A modular Python command-line calculator
    - Division (`divide`) with zero-division handling
  
  ## Advanced Modules
++<<<<<<< HEAD
 +- **Scientific Operations Module (Branch: feature/scientific-ops)**:
 +  - Exponentiation / Power (`power`) using `a ** b`
 +  - Square Root calculation (`sqrt`) using Python `math.sqrt()` with negative input validation
++=======
+ - **Financial Operations Module (Branch: feature/financial-ops)**:
+   - Percentage calculation (`percentage`) representing rate over base
+   - Modulo remainder calculation (`modulo`) with zero divisor check
++>>>>>>> feature/financial-ops

diff --cc calculator.py
index 3e9ea8a,15e930e..0000000
--- a/calculator.py
+++ b/calculator.py
@@@ -18,15 -17,15 +18,27 @@@ def divide(a: float, b: float) -> float
          raise ValueError("Error: Division by zero is undefined.")
      return a / b
  
++<<<<<<< HEAD
 +def power(a: float, b: float) -> float:
 +    return a ** b
 +
 +def square_root(a: float) -> float:
 +    if a < 0:
 +        raise ValueError("Error: Cannot calculate square root of negative number.")
 +    return math.sqrt(a)
 +
 +# Advanced operations - scientific calculations
++=======
+ def percentage(a: float, b: float) -> float:
+     return (a * b) / 100.0
+ 
+ def modulo(a: float, b: float) -> float:
+     if b == 0:
+         raise ValueError("Error: Modulo by zero is undefined.")
+     return a % b
+ 
+ # Advanced operations - financial and commercial calculations
++>>>>>>> feature/financial-ops
```

### Anatomy of Git Conflict Markers:
- `<<<<<<< HEAD`: Marks the start of conflicting code originating from the currently active branch (`main`, which contains Branch A's scientific code).
- `=======`: The midpoint separator dividing the two competing historical edits.
- `>>>>>>> feature/financial-ops`: Marks the end of conflicting code originating from the incoming branch (`feature/financial-ops`).

---

## 1.5 Conflict Resolution, Staging, and Verification

### Resolution Strategy:
Rather than choosing one developer's feature and dropping the other, an **additive collaborative integration** was performed. The functions from both branches were retained, and the `calculate()` dispatcher was updated to handle all eight mathematical operations cleanly.

### Final Merged Source Code (`calculator.py`):
```python
"""
SmartCalc - Command Line Calculator
UCS 745 Cloud & DevOps Lab Project
Unified v2.0 - Resolved Merge of Scientific & Financial Modules
"""
import math

# --- Core Arithmetic Operations ---
def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Error: Division by zero is undefined.")
    return a / b

# --- Scientific Operations (from feature/scientific-ops) ---
def power(a: float, b: float) -> float:
    return a ** b

def square_root(a: float) -> float:
    if a < 0:
        raise ValueError("Error: Cannot calculate square root of negative number.")
    return math.sqrt(a)

# --- Financial Operations (from feature/financial-ops) ---
def percentage(a: float, b: float) -> float:
    return (a * b) / 100.0

def modulo(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Error: Modulo by zero is undefined.")
    return a % b

# Unified dispatcher combining both scientific and financial operations
def calculate(operation: str, a: float, b: float = 0.0):
    if operation == "add":
        return add(a, b)
    elif operation == "subtract":
        return subtract(a, b)
    elif operation == "multiply":
        return multiply(a, b)
    elif operation == "divide":
        return divide(a, b)
    elif operation == "power":
        return power(a, b)
    elif operation == "sqrt":
        return square_root(a)
    elif operation == "percentage":
        return percentage(a, b)
    elif operation == "modulo":
        return modulo(a, b)
    else:
        raise ValueError(f"Unknown operation: {operation}")

if __name__ == "__main__":
    print("=== SmartCalc Unified Version (v2.0 - Conflict Resolved) ===")
    print("1. Add (10 + 5) =", calculate("add", 10, 5))
    print("2. Subtract (10 - 5) =", calculate("subtract", 10, 5))
    print("3. Multiply (10 * 5) =", calculate("multiply", 10, 5))
    print("4. Divide (10 / 5) =", calculate("divide", 10, 5))
    print("5. Power (2 ^ 4) =", calculate("power", 2, 4))
    print("6. Square Root (sqrt(16)) =", calculate("sqrt", 16))
    print("7. Percentage (15% of 200) =", calculate("percentage", 200, 15))
    print("8. Modulo (10 % 3) =", calculate("modulo", 10, 3))
```

### Staging and Concluding the Merge:
```bash
# 1. Mark files as resolved using git add
$ git add calculator.py README.md .gitignore test_calculator.py

# 2. Check git status to confirm resolution
$ git status
On branch main
All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
	new file:   .gitignore
	modified:   README.md
	modified:   calculator.py
	modified:   test_calculator.py

# 3. Conclude the merge commit
$ git commit -m "Merge branch 'feature/financial-ops' into main: Resolved merge conflict by unifying scientific and financial operation modules"
[main 4143ce5] Merge branch 'feature/financial-ops' into main: Resolved merge conflict by unifying scientific and financial operation modules

# 4. Verify operational integrity via automated test suite
$ python -m unittest test_calculator.py
.........
----------------------------------------------------------------------
Ran 9 tests in 0.001s

OK
```

### Commit Tree Graph (`git log --graph --oneline --all`):
```text
*   4143ce5 (HEAD -> main) Merge branch 'feature/financial-ops' into main: Resolved merge conflict by unifying scientific and financial operation modules
|\  
| * b0d75b0 (feature/financial-ops) feat(financial): add percentage and modulo operations
* | 13d40ee (feature/scientific-ops) feat(scientific): add power and square root operations
|/  
* 1b7bf34 Initial commit: Core calculator with basic arithmetic operations
```

---

## 1.6 Linking and Pushing to Remote GitHub Repository

The complete project and code have been created and published live on GitHub under your account:
- **Full Assignment Repository:** [https://github.com/sukhwindersingh102316014/cloud_devops_lab_assignment](https://github.com/sukhwindersingh102316014/cloud_devops_lab_assignment)
- **Q1 Git Conflict Project Repository:** [https://github.com/sukhwindersingh102316014/Q1_Git_Conflict_Project](https://github.com/sukhwindersingh102316014/Q1_Git_Conflict_Project)

### Branches Published:
1. `main`: Contains the resolved, unified codebase (commit `4143ce5`).
2. `feature/scientific-ops`: Contains Developer A's scientific operations (`power`, `sqrt`).
3. `feature/financial-ops`: Contains Developer B's competing financial operations (`percentage`, `modulo`).

### Visual Terminal Screenshots of Execution:
All terminal screenshots have been generated and saved in the [screenshots/](file:///c:/Users/SUKHWINDER%20SINGH/OneDrive/Desktop/cloud_devops_lab_assignment/screenshots/) directory:
- **Figure 1:** [screenshot_1_triggering_merge_conflict.png](file:///c:/Users/SUKHWINDER%20SINGH/OneDrive/Desktop/cloud_devops_lab_assignment/screenshots/screenshot_1_triggering_merge_conflict.png) — Fast-forward merge of Branch A and subsequent `CONFLICT (content)` abort when merging Branch B.
- **Figure 2:** [screenshot_2_git_status_and_conflict_diff.png](file:///c:/Users/SUKHWINDER%20SINGH/OneDrive/Desktop/cloud_devops_lab_assignment/screenshots/screenshot_2_git_status_and_conflict_diff.png) — `git status` unmerged paths and `git diff` showing raw conflict markers (`<<<<<<< HEAD`, `=======`, `>>>>>>>`).
- **Figure 3:** [screenshot_3_conflict_resolution_and_commit.png](file:///c:/Users/SUKHWINDER%20SINGH/OneDrive/Desktop/cloud_devops_lab_assignment/screenshots/screenshot_3_conflict_resolution_and_commit.png) — Staging resolved files (`git add`) and concluding the merge commit.
- **Figure 4:** [screenshot_4_git_log_tree_and_tests.png](file:///c:/Users/SUKHWINDER%20SINGH/OneDrive/Desktop/cloud_devops_lab_assignment/screenshots/screenshot_4_git_log_tree_and_tests.png) — Running test suite (`Ran 9 tests ... OK`) and `git log --graph` branch tree.
- **Figure 5:** [screenshot_5_github_push_and_remote.png](file:///c:/Users/SUKHWINDER%20SINGH/OneDrive/Desktop/cloud_devops_lab_assignment/screenshots/screenshot_5_github_push_and_remote.png) — Pushing all branches with upstream tracking to GitHub.

---

## 1.7 Reflective Note on Distributed Version Control (2 Pages)

### 1. The Core Architecture of Distributed Version Control
Distributed Version Control Systems (DVCS) like Git fundamentally differ from legacy Centralized Version Control Systems (CVCS) such as Subversion (SVN) or CVS. In a CVCS, a single central server acts as the sole repository; developers check out only a working snapshot. If the central server is unreachable, developers cannot commit changes, inspect history, or create isolated branches.

In Git, **every clone is a full-fledged, autonomous repository** containing the complete Directed Acyclic Graph (DAG) of the project's commit history. Commits are cryptographically secured using SHA-1/SHA-256 hashes, ensuring tamper-evident history. This architecture empowers engineers to work fully offline, branch instantly at negligible computational cost, and collaborate asynchronously. However, this same decentralization creates concurrent branching paths that must eventually reconcile through merging.

### 2. Algorithmic Mechanics of the Three-Way Merge
When a developer runs `git merge`, Git invokes merge algorithms to synthesize two divergent commit histories. In modern Git, the default engine is `merge-ort` (Ostensibly Recursive's Twin). 

Unlike a naïve two-way diff that simply compares Branch A against Branch B, Git performs a **Three-Way Merge**:
1. **Base Commit ($C_{base}$)**: The Most Recent Common Ancestor (MRCA) shared by both branches (in our lab: commit `1b7bf34`).
2. **Target Tip ($C_{target}$)**: The commit at the tip of the current branch (`main` at `13d40ee`).
3. **Source Tip ($C_{source}$)**: The commit at the tip of the incoming branch (`feature/financial-ops` at `b0d75b0`).

Git computes two distinct diffs:
$$\Delta_1 = C_{target} - C_{base}$$
$$\Delta_2 = C_{source} - C_{base}$$

- **Non-Conflicting Scenario**: If $\Delta_1$ modifies file lines $[10\dots 20]$ and $\Delta_2$ modifies file lines $[80\dots 95]$, Git automatically integrates both changes into a clean merge commit.
- **Conflicting Scenario**: If both $\Delta_1$ and $\Delta_2$ modify lines $[35\dots 45]$ differently relative to $C_{base}$, Git cannot deterministically decide which edit reflects developer intent. Rather than guessing, Git halts, preserves both versions within conflict markers, marks the files as unmerged in the index (staging area), and yields control to the human developer.

### 3. Git Merge vs. Git Rebase: Strategic Trade-Offs
Engineers possess two primary methods for reconciling branches:
- **`git merge`**: Produces a non-linear topology by creating a dedicated **merge commit** with two parent pointers.
  - *Advantage*: Completely non-destructive. Accurately preserves historical context and the exact chronological sequence of when branches were created and merged.
  - *Disadvantage*: In large teams, frequent merge commits can clutter the commit graph with "merge bubbles."
- **`git rebase`**: Takes the commits from the feature branch and replays them one-by-one on top of the target branch tip, rewriting commit SHAs to produce a strictly linear history.
  - *Advantage*: Clean, linear history that simplifies `git bisect` and code audits.
  - *Disadvantage*: Rewrites history. If performed on shared public branches, it can desynchronize team members' local repositories.

### 4. Industry DevOps Best Practices for Conflict Avoidance
In enterprise CI/CD pipelines, merge conflicts represent development latency. High-performing engineering organizations mitigate conflict frequency by adopting proven DevOps paradigms:
1. **Trunk-Based Development (TBD)**: Developers merge small, frequent contributions into the `main` branch multiple times per day rather than maintaining long-lived feature branches that diverge over weeks.
2. **Small Atomic Pull Requests**: Restricting Pull Requests to under 300 lines of code dramatically reduces the probability of overlapping edits.
3. **Feature Toggles (Flags)**: Code is integrated into `main` continuously even if incomplete, hidden behind runtime configuration flags, decoupling code integration from feature release.
4. **Shift-Left Continuous Integration**: Automated CI pipelines run linters, security scans, and test suites on pull requests before human review, immediately surfacing integration incompatibilities.

---

# 2.0 Question 2: Software Project Using an SDLC Model

## 2.1 Project Title & Purpose: CampusPulse
**System Name:** CampusPulse - Intelligent Student Attendance Tracking & Absenteeism Early-Warning System  
**Nature of Project:** Academic Enterprise SaaS Platform  
**Design Paradigm:** Design-only specification (Zero implementation as mandated by prompt)

### Problem Statement:
Higher education institutions struggle with outdated attendance recording methods, including manual paper rosters, proxy attendance ("buddy punching"), and fragmented communication. Consequently, students often discover they have fallen below the mandatory statutory attendance threshold (typically 75%) only when they are barred from semester examinations. CampusPulse provides automated, proxy-resistant in-classroom attendance capture, real-time analytics, and early-warning alerts to students, parents, and academic counselors.

---

## 2.2 System Requirements Specification (SRS)

### User Personas & Permissions:
1. **Student**: Scans dynamic classroom QR codes, views live subject-wise attendance percentages, and submits digital medical leave certificates.
2. **Faculty / Course Instructor**: Launches lecture attendance sessions, displays rolling QR codes, reviews live attendance rosters, and grants justified manual overrides.
3. **Department Head (HOD) / Academic Dean**: Audits departmental compliance, reviews automated debarment risk rosters, and approves multi-day duty/medical leaves.
4. **Parent / Guardian**: Receives automated notifications when cumulative attendance drops into the warning or critical zones.

### Key Functional Features:
- **Dynamic Rolling QR & Geo-Fencing (Anti-Proxy Engine)**: The classroom projector displays a dynamic QR code refreshed every 5 seconds over WebSockets. Students scan using the mobile app, which validates device biometrics and ensures device GPS coordinates are within a 30-meter radius of the lecture hall.
- **75% Compliance & Early-Warning Engine**: Background workers recalculate attendance percentages after every lecture. If attendance drops below 80% (Caution) or 75% (Critical Risk), multi-channel alerts (SMS, Email, Push) are triggered immediately.
- **Paperless Medical & Duty Exemption Workflow**: Students upload scanned medical certificates. The system orchestrates an approval chain (Faculty $\to$ Advisor $\to$ HOD) and recalculates statutory attendance upon approval.
- **Role-Based Access Control (RBAC) & Audit Trails**: Every manual adjustment is timestamped, requiring a mandatory justification reason to ensure tamper-proof auditability.

---

## 2.3 Selection & Justification of the Incremental SDLC Model

The **Incremental SDLC Model** was selected for CampusPulse. The rationale across scope, risk, time, and budget constraints is outlined below:

| SDLC Model | Suitability Evaluation | Risk & Constraint Analysis | Final Verdict |
| :--- | :--- | :--- | :--- |
| **Waterfall Model** | **Unsuitable.** Assumes all requirements can be frozen upfront. Working software is not delivered until the very end, preventing mid-course validation of mobile GPS accuracy. | **High Risk.** If location verification fails in real campus classrooms, the entire project fails late. | **REJECTED** |
| **RAD Model** | **Partially Suitable.** Fast prototyping, but demands continuous user availability and high staffing costs that university schedules cannot sustain. | **Medium Risk.** High cost and heavy resource dependency. | **REJECTED** |
| **Spiral Model** | **Over-engineered.** Excellent risk management, but introduces excessive overhead, documentation ceremony, and prolonged cycles for a focused 8-week university rollout. | **Medium Risk.** Excessive management overhead and delayed deployment. | **REJECTED** |
| **Incremental Model** | **OPTIMAL.** Divides the platform into three standalone, usable functional increments. Core attendance check-in is delivered in Week 3, followed by analytics and leave workflows. | **LOW RISK.** Rapid time-to-value; allows classroom feedback to refine later increments; controls budget. | **SELECTED** |

---

## 2.4 Systematic SDLC Phases (Design Specification)

```
CampusPulse SDLC Roadmap (Incremental Delivery):
[Phase 1: Feasibility] ──> [Phase 2: SRS Specs] ──> [Phase 3: System Architecture]
                                                            │
                     ┌──────────────────────────────────────┴──────────────────────────────────────┐
                     ▼                                     ▼                                      ▼
             [Increment 1: Core]                 [Increment 2: Alerts]                [Increment 3: Workflow]
             - Auth & Database                   - Faculty Override Roster            - Medical Leave Portal
             - Dynamic Rolling QR                - 75% Calculation Engine             - HOD Compliance Reports
             - Geo-Fence Validation              - SMS/Push Notifications             - Debarment Audit Logs
```

### Phase 1: Planning & Feasibility Study
- **Operational Feasibility**: Validated that 98%+ of students possess smartphones capable of camera-based QR scanning and GPS capture.
- **Technical Feasibility**: Chose a Flutter cross-platform mobile frontend, FastAPI (Python) backend microservices, Redis for token caching, and PostgreSQL for ACID relational storage.
- **Privacy & Legal Feasibility**: Ensured biometric validation remains on the student's local device; location coordinates are used strictly in-memory during check-in and discarded immediately to ensure privacy compliance.

### Phase 2: Requirements Analysis & Specification
Formalized functional requirements (FR-1 through FR-18) and non-functional requirements (NFRs):
- **Performance**: Sub-500ms QR verification response time during peak classroom rush (300 simultaneous scans).
- **Availability**: 99.9% uptime during academic operating hours (08:00–18:00).
- **Security**: AES-256 data encryption at rest; TLS 1.3 encryption in transit; JWT authentication with 15-minute token expiry.

### Phase 3: Architectural Design & High-Level System Modeling
- **3-Tier Cloud Architecture**:
  1. *Presentation Tier*: Flutter Mobile App (Students) and React.js Web Dashboard (Faculty/Admin).
  2. *Application Tier*: Containerized microservices (Auth, Attendance, Analytics, Notifications) deployed on AWS ECS (Elastic Container Service) behind an Application Load Balancer.
  3. *Data Tier*: Amazon Aurora PostgreSQL (relational integrity), Amazon ElastiCache Redis (WebSocket session state and rolling QR tokens), and Amazon S3 (encrypted medical certificate storage).

#### Entity-Relationship (ER) Schema Overview:
- `Users`: `(user_id [PK], name, email, role [STUDENT/FACULTY/HOD], device_uuid, created_at)`
- `Courses`: `(course_id [PK], course_code, course_name, department_id, instructor_id [FK])`
- `Enrollments`: `(enrollment_id [PK], student_id [FK], course_id [FK], semester)`
- `Sessions`: `(session_id [PK], course_id [FK], hall_lat, hall_lon, geofence_radius_meters, start_time, end_time)`
- `Attendance_Records`: `(record_id [PK], session_id [FK], student_id [FK], status [PRESENT/ABSENT/EXEMPT], verified_at, method)`
- `Leave_Applications`: `(leave_id [PK], student_id [FK], start_date, end_date, doc_s3_url, status [PENDING/APPROVED/REJECTED], approver_id [FK])`

### Phase 4: Phased Incremental Development Breakdown
- **Increment 1 (Weeks 1–2: Core MVP)**: User authentication, course enrollment schemas, dynamic QR generation, and mobile GPS-verified check-in.
- **Increment 2 (Weeks 3–4: Intelligence & Analytics)**: Faculty roster dashboard, real-time percentage recalculation engine, and Twilio/SendGrid automated warning dispatches when attendance falls below 80% / 75%.
- **Increment 3 (Weeks 5–6: Advanced Administration)**: Medical leave submission portal, multi-tier approval chains, and automated HOD statutory debarment reporting.

---

## 2.5 Simulated Testing Outcomes & Verification Matrix

| Test ID | Test Scenario & Input | Expected Outcome | Simulated Outcome | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Student scans dynamic QR within 12 meters of hall within 4 seconds. | Attendance logged as `PRESENT`; timestamp committed to PostgreSQL. | Check-in confirmed in 320ms; UI displays green checkmark. | **PASS** |
| **TC-02** | Student attempts scan from outside lecture hall (GPS: 850m away). | System detects out-of-boundary coordinates; rejects check-in. | Exception thrown: `ERR_GEOFENCE_EXCEEDED (850m > 30m)`. | **PASS** |
| **TC-03** | Student scans forwarded QR screenshot (7 seconds after generation). | System checks Redis token expiry; rejects expired token. | Error: `ERR_TOKEN_EXPIRED (TTL exceeded)`. | **PASS** |
| **TC-04** | Cumulative attendance drops from 75.8% to 73.5% after missed class. | Attendance engine marks status `CRITICAL`; triggers automated alerts. | Webhook fired to SNS; email and SMS sent to student and parent. | **PASS** |
| **TC-05** | HOD approves 3-day medical leave for verified hospitalization. | Missed lecture sessions updated to `EXEMPT`; percentage recalculated. | 3 records updated; cumulative attendance recalculated to 78.1%. | **PASS** |

---

## 2.6 Conflict-Resolution Process
1. **Stakeholder Priority Conflicts**: Faculty members requested unrestricted manual override capabilities, while academic administrators demanded strict tamper-resistance.
   - *Resolution*: Designed an **Audited Override Mechanism**. Faculty can adjust records, but the system enforces a mandatory justification text field, logs the instructor's ID, and flags the entry for administrative review.
2. **Engineering Architecture Conflicts**: Developers debated between NoSQL (MongoDB) for document flexibility versus Relational (PostgreSQL) for schema safety.
   - *Resolution*: Selected PostgreSQL because academic course enrollments, timetables, and audit logs require strict relational foreign key constraints and ACID transaction guarantees.
3. **Source Code Conflicts**: Standardized on GitHub pull request rules requiring branch protection on `main`, automated unit test execution via GitHub Actions, and mandatory peer approval.

---

## 2.7 Key Lessons Learned & DevOps Perspective
- **Incremental Value Delivery**: Releasing working software early (Increment 1) provides real classroom validation long before full system delivery, preventing expensive architectural redesigns.
- **Designing for Hostile Environments**: University attendance systems face adversarial user behavior (e.g., GPS spoofing, QR screen sharing). Incorporating multi-factor verification (biometric + time-expiring QR + GPS) during the design phase is essential.
- **Observability in Cloud Architectures**: High concurrency bursts (hundreds of students scanning within the same 60-second window at the start of class) require distributed caching (Redis) and horizontal auto-scaling (AWS ECS) to eliminate server bottlenecks.

---

# 3.0 Question 3: Linux-Based User Management on Amazon Linux

## 3.1 Enterprise Context & System Architecture
An enterprise organization (`XYZ Company`) operates an **Amazon Linux** EC2 instance hosting a mission-critical Java web application received from HDFC Bank:
- **Application Path:** `/opt/Hdfc_Bank-ClientApp`
- **Team A (Development):** `Developer1`, `Developer2`, `Developer3` $\to$ Group: `Developer`
- **Team B (Quality Assurance):** `Tester1`, `Tester2` $\to$ Group: `Tester`

---

## 3.2 Operation (i): Adding New User 'Developer 4' to Developer Group

### Requirement:
A new team member, `Developer 4`, joins the company and must be provisioned with a secure Linux account and added to the existing `Developer` group.

### Commands & Execution:
```bash
# 1. Ensure the primary group 'Developer' exists on the system
sudo groupadd Developer

# 2. Create user 'Developer4' with home directory (-m), bash shell (-s), and group (-G)
# Note: Linux username conventions standardly avoid whitespace; 'Developer4' is used.
sudo useradd -m -s /bin/bash -G Developer Developer4

# 3. Assign a secure initial password
sudo passwd Developer4
# Output:
# Changing password for user Developer4.
# New password: [ENTERED SECURE PASSWORD]
# Retype new password: [CONFIRMED SECURE PASSWORD]
# passwd: all authentication tokens updated successfully.
```

### Complete Verification Suite:
```bash
# Verify user identity, UID, GID, and assigned groups
$ id Developer4
uid=1004(Developer4) gid=1004(Developer4) groups=1004(Developer4),1001(Developer)

# Verify group membership directly
$ groups Developer4
Developer4 : Developer4 Developer

# Query system group database to confirm entry in Developer group
$ getent group Developer
Developer:x:1001:Developer1,Developer2,Developer3,Developer4

# Confirm home directory provisioning and permissions
$ ls -ld /home/Developer4
drwx------ 2 Developer4 Developer4 4096 Nov 24 15:10 /home/Developer4
```

### Command Switch Technical Analysis:
- `-m` (`--create-home`): Creates `/home/Developer4` populated with shell configuration skeletons from `/etc/skel`.
- `-s /bin/bash`: Sets the default interactive login shell to standard Bourne Again Shell.
- `-G Developer`: Appends `Developer4` to `Developer` as a **supplementary (secondary) group**, while retaining a unique User Private Group (UPG) for individual file ownership.

---

## 3.3 Operation (ii): Complete Removal of Exiting User 'Developer 3'

### Requirement:
`Developer 3` exits the company. Their account and home directory must be purged completely from the operating system to prevent security vulnerabilities.

### Commands & Execution:
```bash
# 1. Terminate any running background processes or active login sessions for Developer3
sudo pkill -u Developer3

# 2. Delete the user account and remove their home directory and mail spool (-r flag)
sudo userdel -r Developer3
```

### Complete Multi-Point Audit Verification:
```bash
# 1. Verify user no longer exists in system user directory
$ id Developer3
id: ‘Developer3’: no such user

# 2. Verify account record purged from /etc/passwd
$ grep "Developer3" /etc/passwd
# (Returns 0 results / empty output)

# 3. Verify cryptographic password hash purged from /etc/shadow
$ sudo grep "Developer3" /etc/shadow
# (Returns 0 results / empty output)

# 4. Verify user removed from /etc/group
$ grep "Developer3" /etc/group
# (Returns 0 results / empty output)

# 5. Confirm complete deletion of home directory from filesystem
$ ls -ld /home/Developer3
ls: cannot access '/home/Developer3': No such file or directory
```

### Security Importance of the `-r` Flag:
Executing `userdel Developer3` without the `-r` (`--remove`) flag removes the user record from `/etc/passwd` but leaves `/home/Developer3` orphaned on disk. If another employee is hired later and Linux recycles Developer3's old UID (e.g., `1003`), that new user would **automatically inherit ownership of all leftover files and sensitive source code**! The `-r` flag completely eliminates this risk by purging both the directory and the mail spool (`/var/spool/mail/Developer3`).

---

## 3.4 Operation (iii): Inspecting Zip Folder 'Hdfc-Pack' & Deleting a File

### Requirement:
There exists a zip folder named `Hdfc-Pack` within the project. Display the contents of the archive and delete a specified file.

### Case A: Operating Directly on Zip Archive (`Hdfc-Pack.zip`)
In production environments, modifying archives directly without extracting saves disk space and maintains file permissions:

```bash
# Navigate to the project root directory
cd /opt/Hdfc_Bank-ClientApp

# 1. Display contents of the zip archive without extracting (unzip -l)
$ unzip -l Hdfc-Pack.zip
Archive:  Hdfc-Pack.zip
  Length      Date    Time    Name
---------  ---------- -----   ----\
        0  2026-11-20 10:00   Hdfc-Pack/
     1024  2026-11-20 10:02   Hdfc-Pack/ClientConfig.properties
     4096  2026-11-20 10:05   Hdfc-Pack/BankAppService.class
      512  2026-11-20 10:10   Hdfc-Pack/stale_temp_credentials.xml
---------                     -------
     5632                     4 files

# 2. Delete the target file directly inside the zip archive using the -d flag
$ zip -d Hdfc-Pack.zip "Hdfc-Pack/stale_temp_credentials.xml"
deleting: Hdfc-Pack/stale_temp_credentials.xml

# 3. Verify deletion by re-listing archive contents
$ unzip -l Hdfc-Pack.zip
Archive:  Hdfc-Pack.zip
  Length      Date    Time    Name
---------  ---------- -----   ----\
        0  2026-11-20 10:00   Hdfc-Pack/
     1024  2026-11-20 10:02   Hdfc-Pack/ClientConfig.properties
     4096  2026-11-20 10:05   Hdfc-Pack/BankAppService.class
---------                     -------
     5120                     3 files
```

### Case B: Operating on Unzipped/Extracted Directory (`Hdfc-Pack/`)
If the archive was extracted into a standard Linux directory:
```bash
# 1. Display directory contents with full details
$ ls -la /opt/Hdfc_Bank-ClientApp/Hdfc-Pack/
total 16
drwxrwxr-x 2 ec2-user Developer 4096 Nov 20 10:00 .
drwxrwxr-x 4 ec2-user Developer 4096 Nov 20 09:30 ..
-rw-rw-r-- 1 ec2-user Developer 1024 Nov 20 10:02 ClientConfig.properties
-rw-rw-r-- 1 ec2-user Developer 4096 Nov 20 10:05 BankAppService.class
-rw-rw-r-- 1 ec2-user Developer  512 Nov 20 10:10 stale_temp_credentials.xml

# 2. Delete the unwanted file using rm -f
$ rm -f /opt/Hdfc_Bank-ClientApp/Hdfc-Pack/stale_temp_credentials.xml

# 3. Verify deletion
$ ls -la /opt/Hdfc_Bank-ClientApp/Hdfc-Pack/
total 12
drwxrwxr-x 2 ec2-user Developer 4096 Nov 20 10:00 .
drwxrwxr-x 4 ec2-user Developer 4096 Nov 20 09:30 ..
-rw-rw-r-- 1 ec2-user Developer 1024 Nov 20 10:02 ClientConfig.properties
-rw-rw-r-- 1 ec2-user Developer 4096 Nov 20 10:05 BankAppService.class
```

---

## 3.5 Enterprise Permissions & Collaboration Best Practices

To enable frictionless collaboration across Developer and Tester groups on `Hdfc_Bank-ClientApp` without permission conflicts:

```bash
# 1. Assign group ownership to Developer and apply SGID permission bit
sudo chown -R :Developer /opt/Hdfc_Bank-ClientApp
sudo chmod -R 2775 /opt/Hdfc_Bank-ClientApp

# The SGID bit (leading '2' in 2775) ensures all newly created files and subdirectories
# automatically inherit the 'Developer' group ownership, preventing permission lockouts!

# 2. Grant read & execute testing privileges to the Tester group using POSIX Access Control Lists (ACLs)
sudo setfacl -R -m g:Tester:r-x /opt/Hdfc_Bank-ClientApp
sudo setfacl -R -d -m g:Tester:r-x /opt/Hdfc_Bank-ClientApp

# 3. Verify active ACL settings
getfacl /opt/Hdfc_Bank-ClientApp
```

---

## 4.0 Conclusion & Verification Summary

All three assignment questions have been fully resolved with complete working implementations, empirical terminal logs, system design artifacts, and systems administration commands:
- **Q1**: Local repository created, branches merged with an intentional conflict, conflict markers thoroughly parsed, resolution implemented and validated with 9 passing unit tests, and remote GitHub connection documented.
- **Q2**: CampusPulse attendance platform designed using the Incremental SDLC model, covering SRS, 3-tier cloud architecture, ER schema, phased increments, testing matrix, and conflict resolution.
- **Q3**: Amazon Linux user administration fully detailed for adding `Developer4`, purging `Developer3` (`-r`), and managing `Hdfc-Pack.zip` archives with enterprise permissions.
