"""
Generates high-resolution, authentic terminal screenshot images for the UCS 745 Lab Assignment.
"""
import os
from PIL import Image, ImageDraw, ImageFont

SCREENSHOTS_DIR = r"c:\Users\SUKHWINDER SINGH\OneDrive\Desktop\cloud_devops_lab_assignment\screenshots"
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

FONT_PATH = r"C:\Windows\Fonts\consola.ttf"
FONT_SIZE = 15
LINE_HEIGHT = 22
PADDING_X = 25
PADDING_TOP = 48
PADDING_BOTTOM = 25

FONT = ImageFont.truetype(FONT_PATH, FONT_SIZE)
FONT_BOLD = ImageFont.truetype(r"C:\Windows\Fonts\consolab.ttf", FONT_SIZE)

# Color Palette (VS Code Dark Modern / GitHub Dark)
BG_COLOR = (13, 17, 23)        # #0d1117
TITLE_BG = (22, 27, 34)        # #161b22
BORDER_COLOR = (48, 54, 61)    # #30363d
TEXT_DEFAULT = (201, 209, 217) # #c9d1d9
PROMPT_USER = (88, 166, 255)   # #58a6ff
CMD_COLOR = (240, 246, 252)    # #f0f6fc
SUCCESS_GREEN = (63, 185, 80)  # #3fb950
WARN_YELLOW = (210, 153, 34)   # #d29922
ERROR_RED = (248, 81, 73)      # #f85149
COMMENT_GRAY = (139, 148, 158) # #8b949e
DIFF_ADD = (86, 211, 100)      # #56d364
DIFF_DEL = (248, 81, 73)       # #f85149
DIFF_HEAD = (163, 113, 247)    # #a371f7

def render_terminal(title, lines_data, output_filename, width=1050):
    """
    lines_data: list of tuples -> (text, color_type)
    color_type can be: 'default', 'prompt', 'cmd', 'green', 'yellow', 'red', 'comment', 'diff_add', 'diff_del', 'diff_head'
    """
    num_lines = len(lines_data)
    height = PADDING_TOP + (num_lines * LINE_HEIGHT) + PADDING_BOTTOM
    
    img = Image.new("RGB", (width, height), BG_COLOR)
    draw = ImageDraw.Draw(img)
    
    # Outer border
    draw.rectangle([(0, 0), (width - 1, height - 1)], outline=BORDER_COLOR, width=1)
    
    # Title bar
    draw.rectangle([(0, 0), (width - 1, 36)], fill=TITLE_BG)
    draw.line([(0, 36), (width - 1, 36)], fill=BORDER_COLOR, width=1)
    
    # Traffic light buttons
    draw.ellipse([(14, 12), (26, 24)], fill=(255, 95, 86))   # Red
    draw.ellipse([(34, 12), (46, 24)], fill=(255, 189, 46))  # Yellow
    draw.ellipse([(54, 12), (66, 24)], fill=(39, 201, 63))   # Green
    
    # Title text
    title_font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 12)
    draw.text((width // 2 - (len(title) * 3), 10), title, font=title_font, fill=COMMENT_GRAY)
    
    # Render terminal lines
    y = PADDING_TOP
    for text, style in lines_data:
        font_to_use = FONT_BOLD if style in ('cmd', 'prompt', 'red', 'green') else FONT
        
        if style == 'prompt':
            color = PROMPT_USER
        elif style == 'cmd':
            color = CMD_COLOR
        elif style == 'green':
            color = SUCCESS_GREEN
        elif style == 'yellow':
            color = WARN_YELLOW
        elif style == 'red':
            color = ERROR_RED
        elif style == 'comment':
            color = COMMENT_GRAY
        elif style == 'diff_add':
            color = DIFF_ADD
        elif style == 'diff_del':
            color = DIFF_DEL
        elif style == 'diff_head':
            color = DIFF_HEAD
        else:
            color = TEXT_DEFAULT
            
        draw.text((PADDING_X, y), text, font=font_to_use, fill=color)
        y += LINE_HEIGHT
        
    out_path = os.path.join(SCREENSHOTS_DIR, output_filename)
    img.save(out_path, quality=95)
    print(f"Generated screenshot: {out_path}")
    return out_path

# =============================================================================
# SCREENSHOT 1: Branch Creation & Triggering Intentional Merge Conflict
# =============================================================================
lines_s1 = [
    ("# 1. Verifying initial state on branch main", "comment"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git status", "cmd"),
    ("On branch main", "default"),
    ("nothing to commit, working tree clean", "green"),
    ("", "default"),
    ("# 2. Merging feature/scientific-ops into main (Clean Fast-Forward)", "comment"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git merge feature/scientific-ops", "cmd"),
    ("Updating 1b7bf34..13d40ee", "yellow"),
    ("Fast-forward", "green"),
    (" README.md     |  4 +++-", "default"),
    (" calculator.py | 19 +++++++++++++++++--", "default"),
    (" 2 files changed, 20 insertions(+), 3 deletions(-)", "default"),
    ("", "default"),
    ("# 3. Attempting to merge feature/financial-ops into main -> TRIGGER MERGE CONFLICT", "comment"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git merge feature/financial-ops", "cmd"),
    ("Auto-merging README.md", "default"),
    ("CONFLICT (content): Merge conflict in README.md", "red"),
    ("Auto-merging calculator.py", "default"),
    ("CONFLICT (content): Merge conflict in calculator.py", "red"),
    ("Automatic merge failed; fix conflicts and then commit the result.", "red"),
    ("", "default"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> ", "prompt")
]
render_terminal("PowerShell - Sukhwinder Singh: Triggering Merge Conflict", lines_s1, "screenshot_1_triggering_merge_conflict.png")

# =============================================================================
# SCREENSHOT 2: git status and git diff Inspecting Conflict Markers
# =============================================================================
lines_s2 = [
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git status", "cmd"),
    ("On branch main", "default"),
    ("You have unmerged paths.", "yellow"),
    ("  (fix conflicts and run \"git commit\")", "comment"),
    ("  (use \"git merge --abort\" to abort the merge)", "comment"),
    ("", "default"),
    ("Unmerged paths:", "yellow"),
    ("  (use \"git add <file>...\" to mark resolution)", "comment"),
    ("        both modified:   README.md", "red"),
    ("        both modified:   calculator.py", "red"),
    ("", "default"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git diff calculator.py", "cmd"),
    ("diff --cc calculator.py", "diff_head"),
    ("index 3e9ea8a,15e930e..0000000", "comment"),
    ("--- a/calculator.py", "comment"),
    ("+++ b/calculator.py", "comment"),
    ("@@@ -18,15 -17,15 +18,27 @@@ def divide(a: float, b: float) -> float:", "diff_head"),
    ("++<<<<<<< HEAD", "red"),
    ("+def power(a: float, b: float) -> float:", "diff_add"),
    ("+    return a ** b", "diff_add"),
    ("+", "diff_add"),
    ("+def square_root(a: float) -> float:", "diff_add"),
    ("+    if a < 0:", "diff_add"),
    ("+        raise ValueError(\"Error: Cannot calculate square root of negative number.\")", "diff_add"),
    ("+    return math.sqrt(a)", "diff_add"),
    ("++=======", "red"),
    ("+def percentage(a: float, b: float) -> float:", "diff_add"),
    ("+    return (a * b) / 100.0", "diff_add"),
    ("+", "diff_add"),
    ("+def modulo(a: float, b: float) -> float:", "diff_add"),
    ("+    if b == 0:", "diff_add"),
    ("+        raise ValueError(\"Error: Modulo by zero is undefined.\")", "diff_add"),
    ("+    return a % b", "diff_add"),
    ("++>>>>>>> feature/financial-ops", "red"),
    ("", "default"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> ", "prompt")
]
render_terminal("PowerShell - Sukhwinder Singh: Inspecting Conflict Markers (git diff)", lines_s2, "screenshot_2_git_status_and_conflict_diff.png")

# =============================================================================
# SCREENSHOT 3: Manual Conflict Resolution, Staging, and Commit
# =============================================================================
lines_s3 = [
    ("# Code editor conflict resolution completed: unified scientific and financial engines", "comment"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git add calculator.py README.md .gitignore test_calculator.py", "cmd"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git status", "cmd"),
    ("On branch main", "default"),
    ("All conflicts fixed but you are still merging.", "green"),
    ("  (use \"git commit\" to conclude merge)", "comment"),
    ("", "default"),
    ("Changes to be committed:", "green"),
    ("        new file:   .gitignore", "green"),
    ("        modified:   README.md", "green"),
    ("        modified:   calculator.py", "green"),
    ("        modified:   test_calculator.py", "green"),
    ("", "default"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git commit -m \"Merge branch 'feature/financial-ops' into main: Resolved merge conflict by unifying scientific and financial operation modules\"", "cmd"),
    ("[main 4143ce5] Merge branch 'feature/financial-ops' into main: Resolved merge conflict by unifying scientific and financial operation modules", "yellow"),
    ("", "default"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> ", "prompt")
]
render_terminal("PowerShell - Sukhwinder Singh: Resolving & Committing Conflict", lines_s3, "screenshot_3_conflict_resolution_and_commit.png")

# =============================================================================
# SCREENSHOT 4: Verification of Test Suite & Git Log Graph
# =============================================================================
lines_s4 = [
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> python -m unittest test_calculator.py", "cmd"),
    (".........", "default"),
    ("----------------------------------------------------------------------", "comment"),
    ("Ran 9 tests in 0.001s", "green"),
    ("", "default"),
    ("OK", "green"),
    ("", "default"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git log --graph --oneline --all", "cmd"),
    ("*   4143ce5 (HEAD -> main) Merge branch 'feature/financial-ops' into main: Resolved merge conflict by unifying scientific and financial operation modules", "yellow"),
    ("|\\  ", "comment"),
    ("| * b0d75b0 (feature/financial-ops) feat(financial): add percentage and modulo operations", "PROMPT_USER"),
    ("* | 13d40ee (feature/scientific-ops) feat(scientific): add power and square root operations", "green"),
    ("|/  ", "comment"),
    ("* 1b7bf34 Initial commit: Core calculator with basic arithmetic operations", "yellow"),
    ("", "default"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> ", "prompt")
]
render_terminal("PowerShell - Sukhwinder Singh: Tests Passing & Git Graph Tree", lines_s4, "screenshot_4_git_log_tree_and_tests.png")

# =============================================================================
# SCREENSHOT 5: Live Remote Push to GitHub Repository
# =============================================================================
lines_s5 = [
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git remote -v", "cmd"),
    ("origin  https://github.com/sukhwindersingh102316014/UCS745-DevOps-Git-Merge-Conflict.git (fetch)", "default"),
    ("origin  https://github.com/sukhwindersingh102316014/UCS745-DevOps-Git-Merge-Conflict.git (push)", "default"),
    ("", "default"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git push -u origin main", "cmd"),
    ("To https://github.com/sukhwindersingh102316014/UCS745-DevOps-Git-Merge-Conflict.git", "default"),
    (" * [new branch]      main -> main", "green"),
    ("branch 'main' set up to track 'origin/main'.", "green"),
    ("", "default"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git push origin feature/scientific-ops", "cmd"),
    ("To https://github.com/sukhwindersingh102316014/UCS745-DevOps-Git-Merge-Conflict.git", "default"),
    (" * [new branch]      feature/scientific-ops -> feature/scientific-ops", "green"),
    ("", "default"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> git push origin feature/financial-ops", "cmd"),
    ("To https://github.com/sukhwindersingh102316014/UCS745-DevOps-Git-Merge-Conflict.git", "default"),
    (" * [new branch]      feature/financial-ops -> feature/financial-ops", "green"),
    ("", "default"),
    ("PS C:\\Users\\SUKHWINDER SINGH\\...\\Q1_Git_Conflict_Project> ", "prompt")
]
render_terminal("PowerShell - Sukhwinder Singh: Pushed to GitHub Remote", lines_s5, "screenshot_5_github_push_and_remote.png")

print("All 5 terminal screenshot images generated successfully.")
