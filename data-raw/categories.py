"""Category metadata shared by the seed, update and build scripts.

The authoring workbook (inst/extdata/question_bank.xlsx, sheet "categories") is
the editable copy; this module provides the seed values. `update_bank.py` adds
categories that are missing from the workbook (and, with --sync-categories,
overwrites the workbook rows with the values below).
"""

GROUPS = ["Programming & Engineering", "Collaboration"]

CATEGORIES = [
    {
        "category_id": "r", "label": "R Programming", "short": "R", "group": GROUPS[0],
        "color": "#2563EB", "color2": "#7C3AED", "order": 1,
        "tagline": "The language, the tidyverse and the internals.",
        "level_1": "I can run scripts others wrote and make small edits.",
        "level_2": "I write basic scripts with dplyr/ggplot2 and fix common errors with help.",
        "level_3": "I write clean functions, joins and reshapes, and debug on my own.",
        "level_4": "I understand scoping, tidy evaluation and performance, and build packages.",
        "level_5": "I design packages and frameworks, optimise, and mentor others on R internals.",
    },
    {
        "category_id": "sas", "label": "SAS Programming", "short": "SAS", "group": GROUPS[0],
        "color": "#0F766E", "color2": "#2563EB", "order": 2,
        "tagline": "DATA steps, PROCs, macros and clean logs.",
        "level_1": "I can run existing SAS programs and find the output and the log.",
        "level_2": "I write simple DATA steps and PROCs (SORT, FREQ, MEANS) and fix obvious log errors with help.",
        "level_3": "I merge, transpose and report on my own, write basic macros and keep my logs clean.",
        "level_4": "I write robust macros, debug macro resolution and subtle log notes, and QC with PROC COMPARE.",
        "level_5": "I design validated macro libraries and SAS-to-R migrations, and mentor others on SAS internals.",
    },
    {
        "category_id": "git", "label": "Git & Version Control", "short": "Git", "group": GROUPS[0],
        "color": "#F97316", "color2": "#EF4444", "order": 3,
        "tagline": "Branches, history and recovering from mistakes.",
        "level_1": "I can clone and pull with guidance.",
        "level_2": "I commit, push and pull on a single branch.",
        "level_3": "I use feature branches and pull requests and resolve simple conflicts.",
        "level_4": "I rebase, cherry-pick and revert, and recover from mistakes with confidence.",
        "level_5": "I design branching strategies, rewrite history safely and rescue any repo.",
    },
    {
        "category_id": "shiny", "label": "Shiny", "short": "Shiny", "group": GROUPS[0],
        "color": "#0EA5E9", "color2": "#14B8A6", "order": 4,
        "tagline": "Reactivity, modules and production apps.",
        "level_1": "I can run an existing app.",
        "level_2": "I build simple single-file apps with inputs and outputs.",
        "level_3": "I use reactives, validation and modules correctly.",
        "level_4": "I build modular, tested, performant apps and debug the reactive graph.",
        "level_5": "I architect production apps: async, caching, JS interop and deployment at scale.",
    },
    {
        "category_id": "software", "label": "Software Engineering", "short": "Software", "group": GROUPS[0],
        "color": "#10B981", "color2": "#84CC16", "order": 5,
        "tagline": "Design, testing, CI and the craft of code.",
        "level_1": "I write code that runs.",
        "level_2": "I follow style guides and write basic tests.",
        "level_3": "I write testable, reviewed code with CI and pinned environments.",
        "level_4": "I design maintainable systems, refactor safely and lead code reviews.",
        "level_5": "I set engineering standards and architecture for the team.",
    },
    {
        "category_id": "tools", "label": "Internal Tools & Platform", "short": "Tools", "group": GROUPS[0],
        "color": "#A855F7", "color2": "#EC4899", "order": 6,
        "tagline": "Our platforms, pharmaverse packages and validated environments.",
        "level_1": "I know the platforms exist.",
        "level_2": "I use Workbench and the basic team tools day to day.",
        "level_3": "I publish to Connect and use the team's packages and standards on my own.",
        "level_4": "I configure deployments and environments and understand validation requirements.",
        "level_5": "I maintain and extend internal tooling and train others.",
    },
    {
        "category_id": "async", "label": "Async Collaboration", "short": "Async", "group": GROUPS[1],
        "color": "#F59E0B", "color2": "#F43F5E", "order": 7,
        "tagline": "Troubleshooting, reprex, help requests and working across time zones.",
        "level_1": "I ask for a call whenever I am stuck, and mostly rely on real-time replies.",
        "level_2": "I post questions in chat or tickets, but they often need follow-up before anyone can help.",
        "level_3": "I troubleshoot first, and write self-contained help requests with a reprex, clear PRs and handoffs.",
        "level_4": "I map errors to causes quickly, unblock others in writing and document fixes so that they stay solved.",
        "level_5": "I shape the team's async culture: help-request norms, error maps, decision records and documentation.",
    },
]

CATEGORY_IDS = [c["category_id"] for c in CATEGORIES]
CATEGORY_COLUMNS = ["category_id", "label", "short", "group", "color", "color2", "order", "tagline",
                    "level_1", "level_2", "level_3", "level_4", "level_5"]

# Items that moved to another category after the first release, with their new topic and status.
# Ids never change, so existing results stay traceable. Applied by seed_bank.py and update_bank.py.
MOVED_ITEMS: dict[str, tuple[str, str, str]] = {}

# Original Q-Master DB section  ->  (category_id, clean topic name)
SECTION_MAP = {
    "Data Structures (core)": ("r", "Data Structures"),
    "Data Manipulation (core)": ("r", "Data Manipulation"),
    "Data Visualization (core, clinical)": ("r", "Data Visualization"),
    "Reproducible Reports & Pipelines (core, clinical)": ("r", "Reproducible Reports & Pipelines"),
    "Functional Programming & Iteration (core → plus)": ("r", "Functional Programming & Iteration"),
    "Debugging, Errors & Logging (core)": ("r", "Debugging, Errors & Logging"),
    "Performance & Parallelism (Plus → Advanced)": ("r", "Performance & Parallelism"),
    "Data Ingestion & I/O (core, clinical)": ("r", "Data Ingestion & I/O"),
    "6. Package Development (Plus → Advanced)": ("r", "Package Development"),
    "8. Interoperability (Core, Clinical)": ("r", "Interoperability"),
    "2. Version Control with Git (Core)": ("git", "Version Control with Git"),
    "Shiny (Core)": ("shiny", "Shiny"),
    "1. Project Structure (Core, Clinical)": ("software", "Project Structure"),
    "3. Code Quality & Maintainability (Core)": ("software", "Code Quality & Maintainability"),
    "4. Testing & QC (Core, Clinical)": ("software", "Testing & QC"),
    "5. Environment Management (Core)": ("software", "Environment Management"),
    "7. Automation, Collaboration & Execution (Core)": ("software", "Automation, Collaboration & Execution"),
}

# Default IRT parameters (3PL). Items may override irt_a / irt_b in the workbook.
DIFFICULTY_B = {"Easy": -1.25, "Moderate": 0.0, "Advanced": 1.25}
TYPE_A = {"single": 1.5, "multi": 1.7, "order": 1.5, "sjt": 1.1, "open": 1.3, "scenario": 1.4}

# Nine-point difficulty rating: the tier (E/M/A) plus an optional -/+ step of 0.4 logits.
# Used for irt_b when irt_b is blank. Mirrored in R/build_bank.R (QS_RATING_B).
RATING_B = {"E-": -1.65, "E": -1.25, "E+": -0.85,
            "M-": -0.4, "M": 0.0, "M+": 0.4,
            "A-": 0.85, "A": 1.25, "A+": 1.65}
RATING_TIER = {"E": "Easy", "M": "Moderate", "A": "Advanced"}

# Problem-solving facets (tags "ps:<facet>") for items written before v2.3. New items carry their tag
# in the seed files (a "G: ps:<facet>" line). Facets: errors (reading error messages and logs),
# ambiguity (ambiguous or outdated instructions), recovery (conflicts and recovery),
# troubleshooting (systematic troubleshooting).
TAGGED_ITEMS = {
    # errors: read an error message, warning or log note and say what it means
    **{i: "ps:errors" for i in (
        "R-018", "SHY-017", "SAS-014", "SAS-016", "SAS-021", "SAS-031", "SAS-045", "SAS-047", "SAS-049",
        "ASY-037", "ASY-057", "ASY-058", "ASY-059", "ASY-060", "ASY-061", "ASY-064", "ASY-065")},
    # troubleshooting: narrow down a failure systematically
    **{i: "ps:troubleshooting" for i in (
        "R-055", "R-058", "SAS-024", "SAS-046", "SHY-020", "SHY-038", "SWE-019", "SWE-024",
        "ASY-032", "ASY-033", "ASY-034", "ASY-035", "ASY-038", "ASY-039", "ASY-040", "ASY-049", "ASY-066")},
    # ambiguity: ambiguous, conflicting or outdated instructions
    **{i: "ps:ambiguity" for i in ("ASY-015", "ASY-016")},
    # recovery: conflicts, undo and incident recovery
    **{i: "ps:recovery" for i in ("GIT-013", "GIT-016", "GIT-017", "GIT-035", "GIT-036", "SWE-043", "ASY-018")},
}
