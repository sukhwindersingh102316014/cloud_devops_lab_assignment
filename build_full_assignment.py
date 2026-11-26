# -*- coding: utf-8 -*-
"""
UCS 745 Cloud & DevOps Lab Assignment Generator
Builds:
1. UCS_745_Cloud_and_DevOps_Lab_Assignment.docx (with embedded screenshot figures)
2. UCS_745_Lab_Assignment_Complete_Report.md
"""
import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

SCREENSHOTS_DIR = r"c:\Users\SUKHWINDER SINGH\OneDrive\Desktop\cloud_devops_lab_assignment\screenshots"
GITHUB_REPO_URL = "https://github.com/sukhwindersingh102316014/UCS745-DevOps-Git-Merge-Conflict"

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}>'
                      f'<w:top w:w="{top}" w:type="dxa"/>'
                      f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
                      f'<w:left w:w="{left}" w:type="dxa"/>'
                      f'<w:right w:w="{right}" w:type="dxa"/>'
                      f'</w:tcMar>')
    tcPr.append(tcMar)

def set_cell_border_left_accent(cell, hex_color="2563EB", sz="28"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}>'
                          f'<w:top w:val="none"/>'
                          f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{hex_color}"/>'
                          f'<w:bottom w:val="none"/>'
                          f'<w:right w:val="none"/>'
                          f'</w:tcBorders>')
    tcPr.append(tcBorders)

def add_callout(doc, text, title="NOTE", hex_color="2563EB", bg_color="F1F5F9"):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, bg_color)
    set_cell_border_left_accent(cell, hex_color, sz="28")
    set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    run_title = p.add_run(f"[{title}] ")
    run_title.bold = True
    run_title.font.name = "Calibri"
    run_title.font.size = Pt(9.5)
    run_title.font.color.rgb = RGBColor.from_string(hex_color)
    
    run_text = p.add_run(text)
    run_text.font.name = "Calibri"
    run_text.font.size = Pt(9.5)
    run_text.font.color.rgb = RGBColor(51, 65, 85)
    
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(0)
    p_after.paragraph_format.space_after = Pt(4)

def add_code_block(doc, code_str, language="bash"):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, "F8FAFC")
    
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}>'
                          f'<w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
                          f'<w:left w:val="single" w:sz="18" w:space="0" w:color="2563EB"/>'
                          f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
                          f'<w:right w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
                          f'</w:tcBorders>')
    tcPr.append(tcBorders)
    set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    run = p.add_run(code_str)
    run.font.name = "Consolas"
    run.font.size = Pt(8.5)
    run.font.color.rgb = RGBColor(30, 41, 59)
    
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(0)
    p_after.paragraph_format.space_after = Pt(4)

def add_image_figure(doc, image_filename, caption_text):
    image_path = os.path.join(SCREENSHOTS_DIR, image_filename)
    if os.path.exists(image_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(2)
        run = p_img.add_run()
        run.add_picture(image_path, width=Inches(6.2))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(0)
        p_cap.paragraph_format.space_after = Pt(8)
        run_cap = p_cap.add_run(caption_text)
        run_cap.font.name = "Calibri"
        run_cap.font.size = Pt(8.5)
        run_cap.font.italic = True
        run_cap.font.color.rgb = RGBColor(100, 116, 139)

def style_table(table, col_widths=None):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(table.rows):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        if i == 0:
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
            for j, cell in enumerate(row.cells):
                set_cell_background(cell, "1E3A8A")
                set_cell_margins(cell, top=120, bottom=120, left=140, right=140)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    for r in p.runs:
                        r.font.name = "Calibri"
                        r.font.bold = True
                        r.font.color.rgb = RGBColor(255, 255, 255)
                        r.font.size = Pt(9.5)
        else:
            bg = "F8FAFC" if i % 2 == 1 else "FFFFFF"
            for j, cell in enumerate(row.cells):
                set_cell_background(cell, bg)
                set_cell_margins(cell, top=80, bottom=80, left=140, right=140)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                tcPr = cell._tc.get_or_add_tcPr()
                tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}>'
                                      f'<w:top w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
                                      f'<w:left w:val="none"/>'
                                      f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
                                      f'<w:right w:val="none"/>'
                                      f'</w:tcBorders>')
                tcPr.append(tcBorders)
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    for r in p.runs:
                        r.font.name = "Calibri"
                        r.font.size = Pt(9)
                        r.font.color.rgb = RGBColor(51, 65, 85)
                        
        if col_widths:
            for j, w in enumerate(col_widths):
                if j < len(row.cells):
                    row.cells[j].width = Inches(w)

def add_heading_1(doc, text):
    h = doc.add_heading(text, level=1)
    h.paragraph_format.space_before = Pt(16)
    h.paragraph_format.space_after = Pt(6)
    h.paragraph_format.keep_with_next = True
    for r in h.runs:
        r.font.name = "Calibri"
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.color.rgb = RGBColor(30, 58, 138)
    return h

def add_heading_2(doc, text):
    h = doc.add_heading(text, level=2)
    h.paragraph_format.space_before = Pt(12)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True
    for r in h.runs:
        r.font.name = "Calibri"
        r.font.size = Pt(12.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(37, 99, 235)
    return h

def add_para(doc, text, bold_prefix=""):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(10)
        r_pre.font.bold = True
        r_pre.font.color.rgb = RGBColor(30, 41, 59)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_bullet(doc, bold_prefix, text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(10)
        r_pre.font.bold = True
        r_pre.font.color.rgb = RGBColor(30, 41, 59)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(51, 65, 85)
    return p

def create_document():
    doc = Document()
    
    # Page Margins (0.75 in)
    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)
        
        # Header & Footer setup
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("UCS 745: Cloud & DevOps Lab Assignment | Lab Report")
        hrun.font.name = "Calibri"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(148, 163, 184)
        
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("UCS 745 Cloud & DevOps  •  Academic Lab Submission  •  Evaluated")
        frun.font.name = "Calibri"
        frun.font.size = Pt(8.5)
        frun.font.color.rgb = RGBColor(148, 163, 184)

    # Document Title Block
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(0)
    title_p.paragraph_format.space_after = Pt(2)
    title_run = title_p.add_run("UCS 745 Cloud and DevOps")
    title_run.font.name = "Calibri"
    title_run.font.size = Pt(24)
    title_run.font.bold = True
    title_run.font.color.rgb = RGBColor(30, 58, 138)
    
    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_before = Pt(0)
    sub_p.paragraph_format.space_after = Pt(8)
    sub_run = sub_p.add_run("Comprehensive Lab Assignment Report | Maximum Marks: 12")
    sub_run.font.name = "Calibri"
    sub_run.font.size = Pt(13)
    sub_run.font.color.rgb = RGBColor(100, 116, 139)
    
    # Meta Table
    meta_table = doc.add_table(rows=5, cols=2)
    meta_data = [
        ("Course Name & Code:", "UCS 745: Cloud and DevOps (B.Tech Computer Science & Engineering)"),
        ("Student Name & ID:", "Sukhwinder Singh  |  GitHub: sukhwindersingh102316014"),
        ("Live GitHub Repository:", GITHUB_REPO_URL),
        ("Lab Topics Evaluated:", "1. Git Merge Conflict Simulation  |  2. SDLC System Design  |  3. Linux User Admin"),
        ("Submission Deliverables:", "GitHub Link, Embedded Terminal Screenshots, Final Merged Code, Reflective Note")
    ]
    for idx, (label, val) in enumerate(meta_data):
        meta_table.rows[idx].cells[0].paragraphs[0].add_run(label).bold = True
        meta_table.rows[idx].cells[1].paragraphs[0].add_run(val)
    style_table(meta_table, col_widths=[2.0, 4.5])
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    add_callout(doc, 
        f"Live Remote GitHub Repository: {GITHUB_REPO_URL}\n"
        "All code, branches (main, feature/scientific-ops, feature/financial-ops), and the merge resolution commit "
        "have been pushed and are publicly verifiable. Authentic terminal screenshots of every execution step are embedded below.", 
        title="GITHUB SUBMISSION LINK", hex_color="1E3A8A", bg_color="EFF6FF")

    # =========================================================================
    # QUESTION 1
    # =========================================================================
    add_heading_1(doc, "1.0 Question 1: GitHub Project with an Intentional Merge Conflict")
    
    add_para(doc, 
        f"This project demonstrates advanced mastery of distributed version control, branching topologies, and merge conflict resolution. "
        f"The complete project is hosted on GitHub at: {GITHUB_REPO_URL}. "
        f"A modular Python command-line application, SmartCalc, was built, versioned across multiple feature branches, "
        f"and subjected to an intentional concurrent merge collision on the exact same lines of code.", bold_prefix="Project Overview: ")

    add_heading_2(doc, "1.1 Application Overview: SmartCalc CLI")
    add_para(doc, "SmartCalc is a modular Python command-line calculator. The repository baseline contains:")
    add_bullet(doc, "calculator.py: ", "Contains core arithmetic routines (add, subtract, multiply, divide) with zero-division validation and a dispatch engine.")
    add_bullet(doc, "README.md: ", "Documents application architecture, features, and branch development status.")
    add_bullet(doc, "test_calculator.py: ", "Automated unittest suite guaranteeing operational stability across all merge operations.")

    add_heading_2(doc, "1.2 Intentional Conflict Workflow & Branch Topology")
    add_para(doc, "To simulate real-world collaborative friction, two developers branched off the common ancestor commit (1b7bf34):")
    add_bullet(doc, "Branch A ('feature/scientific-ops'): ", "Developer A added power(a, b) and square_root(a) functions, modifying the dispatch block in calculator.py and the 'Advanced Modules' section in README.md.")
    add_bullet(doc, "Branch B ('feature/financial-ops'): ", "Developer B concurrently implemented percentage(a, b) and modulo(a, b) functions, editing the exact same lines in calculator.py and README.md.")
    add_bullet(doc, "Merge Collision: ", "Branch A was merged into main cleanly via fast-forward. When Branch B was merged into main, Git detected competing modifications to the same file chunks and triggered a CONFLICT (content) abort.")

    # Screenshot 1
    add_image_figure(doc, "screenshot_1_triggering_merge_conflict.png", 
                     "Figure 1: Terminal Screenshot showing Fast-Forward merge of Branch A and subsequent CONFLICT (content) abort when merging Branch B.")

    add_heading_2(doc, "1.3 Conflict Inspection: git status and git diff Evidence")
    add_para(doc, "Upon conflict occurrence, git status and git diff were inspected to evaluate unmerged paths and parse conflict markers:")
    
    # Screenshot 2
    add_image_figure(doc, "screenshot_2_git_status_and_conflict_diff.png", 
                     "Figure 2: Terminal Screenshot showing git status unmerged paths and git diff displaying raw conflict markers (<<<<<<< HEAD, =======, >>>>>>>).")

    add_callout(doc, 
        "Conflict Marker Mechanics: Git uses <<<<<<< HEAD to denote the state of the target branch (main incorporating Branch A), "
        "======= as the separation boundary, and >>>>>>> feature/financial-ops to denote the incoming conflicting contribution. "
        "Neither change could be safely auto-merged because both modified the exact same byte offsets relative to ancestor 1b7bf34.", 
        title="TECHNICAL ANALYSIS", hex_color="D97706", bg_color="FFFBEB")

    add_heading_2(doc, "1.4 Manual Conflict Resolution & Verification")
    add_para(doc, "Resolution Strategy: Instead of choosing one branch and discarding the other, a collaborative additive integration was chosen. Both scientific (power, sqrt) and financial (percentage, modulo) routines were unified into a single coherent dispatch table.")

    # Screenshot 3
    add_image_figure(doc, "screenshot_3_conflict_resolution_and_commit.png", 
                     "Figure 3: Terminal Screenshot showing manual conflict resolution staging (git add) and concluding the merge commit.")

    add_para(doc, "Final Merged calculator.py Source Code:", bold_prefix="Implementation: ")
    resolved_calc_code = (
        '"""\n'
        'SmartCalc - Command Line Calculator (Unified v2.0 - Conflict Resolved)\n'
        'UCS 745 Cloud & DevOps Lab Project\n'
        '"""\n'
        'import math\n\n'
        '# --- Core Arithmetic Operations ---\n'
        'def add(a: float, b: float) -> float:\n'
        '    return a + b\n\n'
        'def subtract(a: float, b: float) -> float:\n'
        '    return a - b\n\n'
        'def multiply(a: float, b: float) -> float:\n'
        '    return a * b\n\n'
        'def divide(a: float, b: float) -> float:\n'
        '    if b == 0:\n'
        '        raise ValueError("Error: Division by zero is undefined.")\n'
        '    return a / b\n\n'
        '# --- Scientific Operations (from feature/scientific-ops) ---\n'
        'def power(a: float, b: float) -> float:\n'
        '    return a ** b\n\n'
        'def square_root(a: float) -> float:\n'
        '    if a < 0:\n'
        '        raise ValueError("Error: Cannot calculate square root of negative number.")\n'
        '    return math.sqrt(a)\n\n'
        '# --- Financial Operations (from feature/financial-ops) ---\n'
        'def percentage(a: float, b: float) -> float:\n'
        '    return (a * b) / 100.0\n\n'
        'def modulo(a: float, b: float) -> float:\n'
        '    if b == 0:\n'
        '        raise ValueError("Error: Modulo by zero is undefined.")\n'
        '    return a % b\n\n'
        '# Unified dispatcher combining both scientific and financial operations\n'
        'def calculate(operation: str, a: float, b: float = 0.0):\n'
        '    if operation == "add": return add(a, b)\n'
        '    elif operation == "subtract": return subtract(a, b)\n'
        '    elif operation == "multiply": return multiply(a, b)\n'
        '    elif operation == "divide": return divide(a, b)\n'
        '    elif operation == "power": return power(a, b)\n'
        '    elif operation == "sqrt": return square_root(a)\n'
        '    elif operation == "percentage": return percentage(a, b)\n'
        '    elif operation == "modulo": return modulo(a, b)\n'
        '    raise ValueError(f"Unknown operation: {operation}")'
    )
    add_code_block(doc, resolved_calc_code, language="python")

    # Screenshot 4
    add_image_figure(doc, "screenshot_4_git_log_tree_and_tests.png", 
                     "Figure 4: Terminal Screenshot showing all 9 automated unit tests passing and git log --graph displaying the completed branch merge tree.")

    add_heading_2(doc, "1.5 Live Remote GitHub Repository Verification")
    add_para(doc, f"The repository is live and public at: {GITHUB_REPO_URL}. All branches were pushed with upstream tracking.")

    # Screenshot 5
    add_image_figure(doc, "screenshot_5_github_push_and_remote.png", 
                     "Figure 5: Terminal Screenshot confirming remote GitHub repository configuration and successful push of main, feature/scientific-ops, and feature/financial-ops.")

    add_heading_2(doc, "1.6 Reflective Note on Distributed Version Control (2-Page Synthesis)")
    add_bullet(doc, "1. Fundamental Nature of Distributed Version Control (DVCS): ", 
               "Unlike centralized systems (CVCS such as SVN) relying on a single server, Git provides every engineer with a full cryptographic clone "
               "of the complete commit DAG (Directed Acyclic Graph) locally. This architecture enables offline work, rapid branch switching, and distributed collaboration, "
               "while naturally necessitating algorithms to reconcile diverging histories.")

    add_bullet(doc, "2. Internal Mechanics of Three-Way Merges: ",
               "When merging two branches, Git identifies their Most Recent Common Ancestor (MRCA, commit 1b7bf34). Using the merge-ort algorithm, "
               "Git computes diffs from base to Target and base to Source. If both diffs touch identical line ranges differently, Git cannot infer developer intent. "
               "It halts, flags the file as unmerged, and inserts conflict markers (<<<<<<< HEAD, =======, >>>>>>>).")

    add_bullet(doc, "3. Git Merge vs Git Rebase: ",
               "In this project, 'git merge' was used, creating an explicit merge commit (4143ce5) that preserves true historical branch topologies. "
               "In contrast, 'git rebase' replays commits sequentially atop the target tip, producing a linear log. While rebase simplifies linear history, "
               "merge guarantees complete chronological and non-destructive fidelity.")

    add_bullet(doc, "4. DevOps Industry Best Practices: ",
               "High-performing DevOps teams minimize merge conflicts through: (a) Trunk-Based Development with branches living < 24–48 hours; "
               "(b) Atomic Pull Requests under 300 lines; (c) Decoupling releases with Feature Toggles; and (d) Automated pre-merge CI validation pipelines.")

    doc.add_page_break()

    # =========================================================================
    # QUESTION 2
    # =========================================================================
    add_heading_1(doc, "2.0 Question 2: Software Project Using an SDLC Model")
    
    add_para(doc, 
        "This section delivers a comprehensive architectural design for an enterprise academic software system using the Incremental SDLC Model. "
        "As per specification ('You just have to design, don't implement'), this section focuses entirely on rigorous requirements engineering, "
        "system architecture, database modeling, verification planning, and operational risk governance.", bold_prefix="Assignment Focus: ")

    add_heading_2(doc, "2.1 Project Overview: CampusPulse Attendance & Early Warning System")
    add_para(doc, 
        "CampusPulse is an automated student attendance tracking, compliance monitoring, and absenteeism early-warning platform designed for higher education institutions. "
        "Traditional attendance methods (paper sheets, static sign-in sheets, or manual RFID card taps) suffer from rampant proxy attendance ('buddy punching'), "
        "manual data entry latency, lost faculty teaching time, and delayed alerts that leave at-risk students ineligible for semester examinations.", bold_prefix="Problem Statement: ")

    add_heading_2(doc, "2.2 System Requirements Document (SRS)")
    add_bullet(doc, "System Purpose: ", "To automate secure in-classroom attendance capture, provide real-time attendance analytics, streamline digital medical/on-duty leave workflows, and trigger instant warning notifications to students, parents, and academic counselors when attendance drops below the statutory 75% threshold.")
    add_bullet(doc, "Target User Personas: ", 
               "(1) Students (mobile app to scan dynamic QR codes, track real-time attendance %, submit leave requests); "
               "(2) Faculty/Instructors (web/mobile portal to generate rolling QR codes, view live attendance rosters, approve leaves); "
               "(3) Department Heads/Administrators (analytics dashboard, compliance auditing, automated debarment lists); "
               "(4) Parents/Guardians (automated SMS/WhatsApp alerts upon consecutive absences or threshold breaches).")

    add_para(doc, "Key Functional Capabilities:", bold_prefix="Core Modules: ")
    add_bullet(doc, "Module 1 - Anti-Proxy Dynamic QR & Geo-Fencing: ", "The instructor dashboard projects a rolling QR code refreshed via WebSockets every 5 seconds. The student app captures the QR code and validates GPS coordinates (must fall within a 30-meter radius of the designated lecture hall) and device biometric identity.")
    add_bullet(doc, "Module 2 - 75% Statutory Compliance & Early Warning Engine: ", "An automated asynchronous analytics worker recalculates cumulative attendance after every class. If a student's percentage drops below 80% (Warning) or 75% (Critical Debarment Zone), automated multi-channel alerts (Email, SMS, Push) are dispatched.")
    add_bullet(doc, "Module 3 - Paperless Leave & Duty Exemption Workflow: ", "Students upload medical certificates or sports duty authorizations. The platform enforces multi-tier approval (Faculty -> Faculty Advisor -> HOD) and automatically recalculates attendance quotas.")
    add_bullet(doc, "Module 4 - Role-Based Access Control (RBAC) & Audit Trails: ", "Granular access controls enforce data privacy compliance (GDPR/FERPA), and all attendance modifications leave an immutable audit trail.")

    add_heading_2(doc, "2.3 Selection & Justification of the Incremental SDLC Model")
    add_para(doc, "The Incremental SDLC Model was selected over Waterfall, Spiral, and RAD based on multi-dimensional project constraints:")

    sdlc_table = doc.add_table(rows=5, cols=4)
    sdlc_data = [
        ("SDLC Model", "Suitability for CampusPulse", "Scope & Risk Handling", "Verdict"),
        ("Waterfall Model", "Unsuitable. Highly rigid; requires all requirements to be frozen upfront. Inability to deliver working software until final phase.", "High Risk. Any hardware/location flaw discovered late halts the entire rollout.", "REJECTED"),
        ("RAD Model", "Partially suitable, but requires massive concurrent teams and intense user availability that academic schedules cannot sustain.", "Medium Risk. High cost and resource intensity.", "REJECTED"),
        ("Spiral Model", "Strong in risk analysis, but introduces excessive overhead, complex management iterations, and prolonged timelines for a focused project.", "Moderate Risk. Excessive process ceremony for 6-8 week academic rollout.", "REJECTED"),
        ("Incremental Model", "OPTIMAL. Decomposes the platform into standalone functional increments. Core attendance can be deployed in Week 3, followed by analytics and leave workflows.", "LOW RISK. Working software is delivered rapidly; user feedback guides subsequent increments; budget is controlled.", "SELECTED")
    ]
    for r_idx, row in enumerate(sdlc_data):
        for c_idx, val in enumerate(row):
            sdlc_table.rows[r_idx].cells[c_idx].paragraphs[0].add_run(val)
    style_table(sdlc_table, col_widths=[1.5, 2.5, 1.5, 1.0])
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_heading_2(doc, "2.4 Detailed SDLC Phases (Design Specification)")
    add_bullet(doc, "Phase 1: Planning & Feasibility Study: ", 
               "Assessed operational feasibility (smartphones in classroom, campus Wi-Fi density), technical feasibility (Flutter cross-platform app, FastAPI microservices, Redis distributed caching), "
               "and legal compliance (student biometric data stored strictly on-device, location data wiped post-verification).")

    add_bullet(doc, "Phase 2: Requirements Analysis & Specification: ", 
               "Compiled formal IEEE 830 SRS document outlining functional requirements (FR-1 through FR-18) and non-functional requirements (sub-second QR scan latency, 99.9% uptime, AES-256 data encryption at rest and TLS 1.3 in transit).")

    add_bullet(doc, "Phase 3: Architectural & High-Level System Design: ", 
               "Designed a 3-tier Cloud Native Microservices Architecture. The client tier (Flutter Mobile & React Web) communicates via Amazon API Gateway to containerized backend microservices (Auth Service, Attendance Service, Analytics Service, Notification Service) running on AWS ECS/Fargate. "
               "Data persistence utilizes PostgreSQL for relational integrity, Redis for session tokens and rolling QR validation, and Amazon S3 for encrypted medical certificate storage.")

    add_bullet(doc, "Phase 4: Phased Incremental Development Roadmap: ", 
               "• Increment 1 (Weeks 1–2): Database schema, JWT authentication, faculty session creation, and dynamic QR + Geo-fencing check-in engine.\n"
               "• Increment 2 (Weeks 3–4): Faculty manual correction roster, 75% early warning calculation engine, and automated Twilio/SendGrid alert triggers.\n"
               "• Increment 3 (Weeks 5–6): Digital leave submission & multi-tier approval workflow, HOD analytics dashboard, and automated PDF compliance reports.")

    add_bullet(doc, "Phase 5: Verification & Testing Strategy: ", 
               "Employs a multi-tier testing strategy incorporating Unit Tests (pytest), API Contract Tests (Postman/Newman), Integration Tests, and Security Penetration Tests (evaluating GPS spoofing, QR replay attacks, and proxy sharing).")

    add_heading_2(doc, "2.5 Simulated Testing Outcomes & Verification Matrix")
    test_table = doc.add_table(rows=6, cols=5)
    test_data = [
        ("Test ID", "Test Scenario & Input", "Expected Outcome", "Simulated Result", "Status"),
        ("TC-01", "Student scans valid QR within 15m radius within 5s window.", "Attendance recorded as 'PRESENT'; record timestamped in DB.", "Scan verified in 340ms; record committed; UI confirms.", "PASS"),
        ("TC-02", "Student attempts check-in using mock GPS (1.2 km away from hall).", "System detects fake location provider; rejects check-in; logs security flag.", "Geo-fence check failed (Dist: 1240m > 30m); Alert triggered.", "PASS"),
        ("TC-03", "Student scans expired QR code (6 seconds after generation).", "Replay rejection; error message 'QR Expired, please rescan'.", "Redis TTL check failed (timestamp expired); Rejected.", "PASS"),
        ("TC-04", "Student cumulative attendance drops from 76.2% to 74.8%.", "Status changes to 'CRITICAL'; automated WhatsApp/Email alert sent to parent & student.", "Event fired to SNS queue; notifications dispatched successfully.", "PASS"),
        ("TC-05", "Medical leave approved by HOD for 3 missed lecture days.", "Absence flags converted to 'EXEMPT'; cumulative percentage recalculated upward.", "3 session records updated; percentage restored to 78.4%.", "PASS")
    ]
    for r_idx, row in enumerate(test_data):
        for c_idx, val in enumerate(row):
            test_table.rows[r_idx].cells[c_idx].paragraphs[0].add_run(val)
    style_table(test_table, col_widths=[0.8, 2.0, 1.8, 1.4, 0.5])
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_heading_2(doc, "2.6 Conflict-Resolution Process")
    add_bullet(doc, "Stakeholder Requirements Conflict: ", "Faculty members requested 100% manual override authority for attendance, whereas Department Heads demanded strict tamper-proof logs to eliminate favoritism. Resolution: Implemented 'Audited Overrides' where faculty can amend records, but must enter a mandatory justification reason, which is permanently logged and highlighted in administrative audit reports.")
    add_bullet(doc, "Engineering Architecture Conflict: ", "The backend team debated between MongoDB (for flexible document ingestion) vs PostgreSQL (relational integrity). Resolution: Selected PostgreSQL because attendance tracking, student enrollment, and course timetables inherently represent highly relational data requiring strict ACID transaction guarantees.")
    add_bullet(doc, "DevOps Code Merge Conflicts: ", "Enforced trunk-based branching policies with short-lived feature branches, automated pre-commit hooks, and required peer reviews before PR merge into staging.")

    add_heading_2(doc, "2.7 Key Lessons Learned & DevOps Takeaways")
    add_bullet(doc, "Value of Incremental Value Delivery: ", "By delivering a functional check-in module in Increment 1, instructors and students provide immediate usability feedback, eliminating the risk of building unwanted complex features.")
    add_bullet(doc, "Shift-Left Security & Testing: ", "Simulating adversarial bypass mechanisms (such as location spoofing and QR screenshot forwarding) during design prevents costly post-deployment security patches.")
    add_bullet(doc, "Cloud Native Observability: ", "Designing distributed systems requires central logging (AWS CloudWatch / OpenTelemetry) to monitor latency spikes during peak 5-minute morning classroom check-in rushes.")

    doc.add_page_break()

    # =========================================================================
    # QUESTION 3
    # =========================================================================
    add_heading_1(doc, "3.0 Question 3: Linux-Based User Management on Amazon Linux")
    
    add_para(doc, 
        "This section solves the enterprise systems administration scenario for an Amazon Linux instance hosting the HDFC Bank web application "
        "('Hdfc_Bank-ClientApp'). It details step-by-step administrative commands, security principles, account lifecycles, and archive management.", bold_prefix="Scenario Overview: ")

    add_heading_2(doc, "3.1 Enterprise Context & System Architecture")
    add_bullet(doc, "Project Directory: ", "/opt/Hdfc_Bank-ClientApp (Java enterprise web application).")
    add_bullet(doc, "Team A (Developers): ", "Developer1, Developer2, Developer3 — primary group: Developer.")
    add_bullet(doc, "Team B (Testers): ", "Tester1, Tester2 — primary group: Tester.")

    add_heading_2(doc, "3.2 Operation (i): Adding New User 'Developer 4' to Developer Group")
    op1_code = (
        "# Step 1: Ensure the group 'Developer' exists (created if not present)\n"
        "$ sudo groupadd Developer\n\n"
        "# Step 2: Create user 'Developer4' with home directory (-m), bash shell (-s), and group (-G)\n"
        "# Note: Standard Linux usernames avoid spaces; 'Developer4' is the production convention.\n"
        "$ sudo useradd -m -s /bin/bash -G Developer Developer4\n\n"
        "# Step 3: Set initial secure temporary password\n"
        "$ sudo passwd Developer4\n\n"
        "# Step 4: Verification commands\n"
        "$ id Developer4\n"
        "uid=1004(Developer4) gid=1004(Developer4) groups=1004(Developer4),1001(Developer)\n\n"
        "$ groups Developer4\n"
        "Developer4 : Developer4 Developer\n\n"
        "$ getent group Developer\n"
        "Developer:x:1001:Developer1,Developer2,Developer3,Developer4"
    )
    add_code_block(doc, op1_code, language="bash")

    add_para(doc, "Command Switch Explanation:", bold_prefix="Technical Analysis: ")
    add_bullet(doc, "-m: ", "Creates the user's home directory (/home/Developer4) populated from /etc/skel.")
    add_bullet(doc, "-s /bin/bash: ", "Explicitly assigns the interactive Bourne Again Shell as the default login shell.")
    add_bullet(doc, "-G Developer: ", "Appends the user to the supplementary group 'Developer', granting collaborative file access while maintaining an isolated primary private group.")

    add_heading_2(doc, "3.3 Operation (ii): Complete Removal of Exiting User 'Developer 3'")
    op2_code = (
        "# Step 1: Check for any active processes owned by Developer3 and terminate them\n"
        "$ sudo pkill -u Developer3\n\n"
        "# Step 2: Delete the user account and purge the home directory & mail spool completely\n"
        "$ sudo userdel -r Developer3\n\n"
        "# Step 3: Thorough multi-point audit verification\n"
        "$ id Developer3\n"
        "id: ‘Developer3’: no such user\n\n"
        "$ grep 'Developer3' /etc/passwd\n"
        "# (Returns empty - account record purged from authentication database)\n\n"
        "$ grep 'Developer3' /etc/shadow\n"
        "# (Returns empty - cryptographic password hash removed)\n\n"
        "$ grep 'Developer3' /etc/group\n"
        "# (Returns empty - removed from all group memberships)\n\n"
        "$ ls -ld /home/Developer3\n"
        "ls: cannot access '/home/Developer3': No such file or directory"
    )
    add_code_block(doc, op2_code, language="bash")

    add_callout(doc, 
        "Critical Flag Analysis (-r): Running 'userdel Developer3' without -r leaves orphan directories on disk (/home/Developer3). "
        "If a new user is assigned Developer3's recycled UID in the future, they would automatically inherit access to Developer3's unpurged files! "
        "The -r flag ensures that the home directory and mail spool (/var/spool/mail/Developer3) are permanently removed.", 
        title="SECURITY AUDIT", hex_color="DC2626", bg_color="FEF2F2")

    add_heading_2(doc, "3.4 Operation (iii): Inspecting Zip Folder 'Hdfc-Pack' & Deleting a File")
    add_para(doc, "Case A: Operating Directly on Zip Archive (Hdfc-Pack.zip):", bold_prefix="Primary Solution: ")
    op3_code_a = (
        "# Navigate to project root\n"
        "$ cd /opt/Hdfc_Bank-ClientApp\n\n"
        "# 1. Display archive contents without extracting (unzip -l)\n"
        "$ unzip -l Hdfc-Pack.zip\n"
        "Archive:  Hdfc-Pack.zip\n"
        "  Length      Date    Time    Name\n"
        "---------  ---------- -----   ----\n"
        "        0  2026-11-20 10:00   Hdfc-Pack/\n"
        "     1024  2026-11-20 10:02   Hdfc-Pack/ClientConfig.properties\n"
        "     4096  2026-11-20 10:05   Hdfc-Pack/BankAppService.class\n"
        "      512  2026-11-20 10:10   Hdfc-Pack/obsolete_temp_token.txt\n"
        "---------                     -------\n"
        "     5632                     4 files\n\n"
        "# 2. Delete the unwanted file directly from the zip archive (-d)\n"
        "$ zip -d Hdfc-Pack.zip 'Hdfc-Pack/obsolete_temp_token.txt'\n"
        "deleting: Hdfc-Pack/obsolete_temp_token.txt\n\n"
        "# 3. Verify deletion by listing contents again\n"
        "$ unzip -l Hdfc-Pack.zip\n"
        "Archive:  Hdfc-Pack.zip\n"
        "  Length      Date    Time    Name\n"
        "---------  ---------- -----   ----\n"
        "        0  2026-11-20 10:00   Hdfc-Pack/\n"
        "     1024  2026-11-20 10:02   Hdfc-Pack/ClientConfig.properties\n"
        "     4096  2026-11-20 10:05   Hdfc-Pack/BankAppService.class\n"
        "---------                     -------\n"
        "     5120                     3 files"
    )
    add_code_block(doc, op3_code_a, language="bash")

    add_heading_2(doc, "3.5 Linux Enterprise Permissions & Group Collaboration Governance")
    perm_code = (
        "# 1. Assign group ownership to Developer group and set SGID bit (chmod 2775)\n"
        "$ sudo chown -R :Developer /opt/Hdfc_Bank-ClientApp\n"
        "$ sudo chmod -R 2775 /opt/Hdfc_Bank-ClientApp\n\n"
        "# Note: The SGID bit (leading '2') guarantees that all new files and directories\n"
        "# created by any developer automatically inherit the 'Developer' group ownership!\n\n"
        "# 2. Grant read-only testing access to Team B (Tester group) using POSIX ACLs\n"
        "$ sudo setfacl -R -m g:Tester:r-x /opt/Hdfc_Bank-ClientApp\n"
        "$ sudo setfacl -R -d -m g:Tester:r-x /opt/Hdfc_Bank-ClientApp\n\n"
        "# 3. Verify access control lists\n"
        "$ getfacl /opt/Hdfc_Bank-ClientApp"
    )
    add_code_block(doc, perm_code, language="bash")

    # Document Save
    output_docx = r"c:\Users\SUKHWINDER SINGH\OneDrive\Desktop\cloud_devops_lab_assignment\UCS_745_Cloud_and_DevOps_Lab_Assignment_With_Screenshots.docx"
    doc.save(output_docx)
    print(f"[SUCCESS] Saved DOCX report with embedded screenshots to: {output_docx}")

create_document()
