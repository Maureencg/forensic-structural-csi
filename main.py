
"""
Structural CSI: Building Failure Investigation Tool

An educational website that investigates possible reasons a building
component may have failed. It calculates stress and compares it with
an example material strength. It is not a real engineering inspection.
"""

from dataclasses import dataclass
import math
from drafter import *


# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

STEEL_STRENGTH = 36000.0
CONCRETE_STRENGTH = 4000.0
TIMBER_STRENGTH = 1000.0

SCENARIOS = [
    "Building Balcony",
    "Parking Garage Column",
    "Structural Beam",
    "Bridge Support",
    "Roof Support",
    "Floor Support",
    "Concrete Pillar"
]

MATERIALS = ["Steel", "Concrete", "Timber"]

POSSIBLE_CAUSES = [
    "Poor construction or installation",
    "Material defects or deterioration",
    "Water damage or corrosion",
    "Foundation movement or settling",
    "Unexpected loads or impact",
    "Design flaws"
]


# --------------------------------------------------
# DATA CLASSES
# --------------------------------------------------

@dataclass
class Evidence:
    """Store information and results for a saved investigation."""
    scenario_name: str
    force: float
    area: float
    material: str
    stress: float
    safety_factor: float
    verdict: str


@dataclass
class State:
    """Store information that persists across website pages."""
    evidence_cases: list[Evidence]
    force_input: str
    area_input: str
    material_selected: str
    current_scenario: str
    current_stress: float
    current_safety_factor: float
    current_verdict: str
    investigator_name: str
    evidence_notes: str
    selected_case: int


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_yield_strength(material: str) -> float:
    """Return the example strength for a selected material."""

    if material == "Steel":
        return STEEL_STRENGTH
    elif material == "Concrete":
        return CONCRETE_STRENGTH
    elif material == "Timber":
        return TIMBER_STRENGTH
    else:
        return 0.0


def calculate_stress(force: float, area: float) -> float:
    """Calculate stress using force divided by area."""

    return force / area


def calculate_safety_factor(strength: float, stress: float) -> float:
    """Calculate the example safety factor."""

    if stress == 0:
        return 0.0

    return strength / stress


def get_verdict(strength: float, stress: float) -> str:
    """Explain what the calculation suggests about the failure."""

    if stress > strength:
        return (
            "POSSIBLE LOAD-RELATED FAILURE: The calculated stress "
            "exceeds the example material strength. The applied "
            "load may have contributed to the damage."
        )
    else:
        return (
            "LOAD ALONE DOES NOT EXPLAIN THE FAILURE: The calculated "
            "stress is below the example material strength. Other "
            "possible causes should be investigated."
        )


def validate_investigation(state: State) -> str:
    """Check that the investigation information is valid."""

    try:
        force = float(state.force_input)
        area = float(state.area_input)
    except (TypeError, ValueError):
        return (
            "Force and area must be numbers. For example, "
            "enter 10000 for force and 10 for area."
        )

    if not math.isfinite(force) or not math.isfinite(area):
        return "Please enter regular numbers."

    if force < 0:
        return "Force cannot be negative."

    if area <= 0:
        return "Area must be greater than zero."

    if force > 1000000000 or area > 1000000000:
        return "Please enter smaller numbers for this example."

    if state.material_selected not in MATERIALS:
        return "Please select a listed material."

    if state.current_scenario not in SCENARIOS:
        return "Please select a listed structural component."

    if not state.investigator_name.strip():
        return "Please enter an investigator name."

    return ""


def explain_cause(cause: str) -> str:
    """Explain how a possible issue could contribute to failure."""

    if cause == "Poor construction or installation":
        return (
            "Incorrect construction or installation can leave a "
            "component weaker than intended or prevent it from "
            "supporting its expected load."
        )

    elif cause == "Material defects or deterioration":
        return (
            "A material may contain defects or become weaker over "
            "time, reducing its ability to support loads."
        )

    elif cause == "Water damage or corrosion":
        return (
            "Water and corrosion can damage materials and reduce "
            "their strength over time."
        )

    elif cause == "Foundation movement or settling":
        return (
            "Movement in a foundation can cause uneven support "
            "and place additional stress on building components."
        )

    elif cause == "Unexpected loads or impact":
        return (
            "An unexpected load or impact can place more force on "
            "a component than it was designed to handle."
        )

    elif cause == "Design flaws":
        return (
            "A design problem can cause forces to be distributed "
            "poorly or leave a component unable to support its loads."
        )

    else:
        return "Please select one of the listed possible causes."


def main_button(words: str, destination: str):
    """Create a button that opens another website route."""

    return Button(words, destination)


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@route
def index(state: State) -> Page:
    """Display the homepage and introduce the investigation."""

    return Page(
        state,
        [
            Header("STRUCTURAL CSI"),
            Header("Building Failure Investigation"),

            Paragraph(
                "A building component has cracked, bent, or failed. "
                "Your job is to investigate what may have contributed "
                "to the problem."
            ),

            Paragraph(
                "Enter information about the component, the force "
                "placed on it, its supporting area, and its material. "
                "The website will calculate stress and compare it "
                "with an example material strength."
            ),

            Header("YOUR CASE FILE"),

            Paragraph(
                "CASE 001: A structural component has failed. "
                "You have been asked to review the evidence and "
                "investigate possible explanations."
            ),

            Header("HOW THE INVESTIGATION WORKS"),

            Paragraph(
                "01. Choose a structural component."
            ),
            Paragraph(
                "02. Enter the force and supporting area."
            ),
            Paragraph(
                "03. Select the material."
            ),
            Paragraph(
                "04. Review the calculations and possible causes."
            ),

            Header("A QUICK EXAMPLE"),

            Paragraph("Force: 10,000 pounds"),
            Paragraph("Area: 10 square inches"),
            Paragraph("Material: Steel"),
            Paragraph("Stress: 10,000 divided by 10 = 1,000 psi"),

            Paragraph(
                "The example steel strength is 36,000 psi. "
                "The example safety factor for this calculation is 36."
            ),

            Paragraph(
                "This is a classroom simulation. Real structural "
                "failures require qualified engineers, inspections, "
                "and much more information."
            ),

            main_button("OPEN THE CASE FILE", "investigation"),
            main_button("HOW THE TOOL WORKS", "about_tool"),
            main_button("VIEW CASE HISTORY", "case_history"),
            main_button("MATERIAL REFERENCE", "material_info")
        ]
    )


# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------

@route
def about_tool(state: State) -> Page:
    """Explain the purpose of the website and its calculations."""

    return Page(
        state,
        [
            Header("ABOUT THE INVESTIGATION"),

            Paragraph(
                "Structural CSI models one small part of a structural "
                "investigation. When a building component fails, "
                "engineers examine loads, dimensions, materials, "
                "design, and construction to understand what happened."
            ),

            Paragraph(
                "This website focuses on force, area, stress, and "
                "example material strength. It gives you a starting "
                "point for understanding the evidence, but it cannot "
                "identify the actual cause of a real failure."
            ),

            Header("IMPORTANT TERMS"),

            Paragraph(
                "Force or load: A push or pull applied to a component. "
                "This activity uses pounds."
            ),

            Paragraph(
                "Area: The cross-sectional area supporting the force. "
                "This activity uses square inches."
            ),

            Paragraph(
                "Stress: The force spread across an area. "
                "Stress equals force divided by area."
            ),

            Paragraph(
                "Safety factor: The example material strength divided "
                "by calculated stress. It compares the material's "
                "example strength with the calculated stress."
            ),

            Header("UNDERSTANDING THE RESULTS"),

            Paragraph(
                "If calculated stress exceeds the example material "
                "strength, the applied load may have contributed "
                "to the failure."
            ),

            Paragraph(
                "If calculated stress is below the example material "
                "strength, the load alone does not explain the failure. "
                "Other possible causes should be investigated."
            ),

            Paragraph(
                "These results are educational comparisons. They "
                "do not certify that a real building is safe or unsafe."
            ),

            main_button("START INVESTIGATION", "investigation"),
            main_button("BACK TO HOME", "index")
        ]
    )


# --------------------------------------------------
# INVESTIGATION WORKSHEET
# --------------------------------------------------

@route
def investigation(state: State) -> Page:
    """Display the form used to enter investigation evidence."""

    return Page(
        state,
        [
            Header("INVESTIGATION WORKSHEET"),

            Paragraph(
                "Enter the information about the structural component. "
                "Use numbers for force and area. The area must be "
                "greater than zero."
            ),

            Header("INVESTIGATOR INFORMATION"),

            Paragraph("Investigator name:"),
            TextBox("investigator_name", state.investigator_name),

            Paragraph(
                "What building component has cracked, bent, or failed?"
            ),

            SelectBox(
                "current_scenario",
                SCENARIOS,
                state.current_scenario
            ),

            Header("PHYSICAL EVIDENCE"),

            Paragraph("Force or load (pounds):"),
            TextBox("force_input", state.force_input),

            Paragraph("Supporting area (square inches):"),
            TextBox("area_input", state.area_input),

            Paragraph("Material:"),
            SelectBox(
                "material_selected",
                MATERIALS,
                state.material_selected
            ),

            Paragraph("Additional case notes (optional):"),
            TextArea("evidence_notes", state.evidence_notes),

            Paragraph(
                "Example: Enter 10000 for force, 10 for area, "
                "and choose Steel."
            ),

            main_button(
                "SUBMIT EVIDENCE & CALCULATE",
                "calculate"
            ),

            main_button("READ ABOUT THE TOOL", "about_tool"),
            main_button("BACK TO HOME", "index")
        ]
    )


# --------------------------------------------------
# CALCULATION ROUTE
# --------------------------------------------------

@route
def calculate(
    state: State,
    investigator_name: str,
    current_scenario: str,
    force_input: str,
    area_input: str,
    material_selected: str,
    evidence_notes: str
) -> Page:
    """Use the latest worksheet inputs to calculate the results."""

    # Save the newly submitted worksheet information.
    state.investigator_name = investigator_name
    state.current_scenario = current_scenario
    state.force_input = force_input
    state.area_input = area_input
    state.material_selected = material_selected
    state.evidence_notes = evidence_notes

    error_message = validate_investigation(state)

    if error_message:
        state.current_verdict = "INPUT ERROR: " + error_message
        return report(state)

    # Convert the entered values into numbers.
    force = float(state.force_input)
    area = float(state.area_input)

    # Get the example strength for the selected material.
    strength = get_yield_strength(state.material_selected)

    # Calculate new results from the latest inputs.
    stress = calculate_stress(force, area)
    safety_factor = calculate_safety_factor(strength, stress)

    # Store the new results in the website state.
    state.current_stress = stress
    state.current_safety_factor = safety_factor
    state.current_verdict = get_verdict(strength, stress)

    return report(state)


# --------------------------------------------------
# RESULTS PAGE
# --------------------------------------------------

@route
def report(state: State) -> Page:
    """Display the calculated results and explain their meaning."""

    content = [
        Header("INVESTIGATION REPORT"),

        Paragraph(
            "Investigator: " + state.investigator_name
        ),

        Paragraph(
            "Component: " + state.current_scenario
        ),

        Paragraph(
            "Material: " + state.material_selected
        ),

        Paragraph(
            "Force: " + state.force_input + " pounds"
        ),

        Paragraph(
            "Area: " + state.area_input + " square inches"
        ),

        Paragraph(
            "Case notes: " + state.evidence_notes
        )
    ]

    if state.current_verdict.startswith("INPUT ERROR"):

        content.extend(
            [
                Header("EVIDENCE NEEDS CORRECTION"),

                Paragraph(state.current_verdict),

                Paragraph(
                    "Check that force and area contain valid numbers, "
                    "area is greater than zero, and the other fields "
                    "are filled in correctly."
                ),

                main_button(
                    "RETURN TO WORKSHEET",
                    "investigation"
                ),

                main_button("BACK TO HOME", "index")
            ]
        )

    else:

        if state.current_stress == 0:

            factor_text = "Not applicable because stress is zero"

            safety_explanation = (
                "No force was entered, so the calculated stress is zero."
            )

        else:

            factor_text = str(
                round(state.current_safety_factor, 2)
            )

            safety_explanation = (
                "The example safety factor compares the material's "
                "example strength with the calculated stress."
            )

        content.extend(
            [
                Header("CALCULATED EVIDENCE"),

                Paragraph(
                    "STRESS: "
                    + str(round(state.current_stress, 2))
                    + " psi"
                ),

                Paragraph(
                    "Stress measures how much force is spread "
                    "across each square inch of the component."
                ),

                Paragraph(
                    "EXAMPLE SAFETY FACTOR: " + factor_text
                ),

                Paragraph(safety_explanation),

                Header("INVESTIGATION FINDING"),

                Paragraph(state.current_verdict),

                Paragraph(
                    "This calculation provides one piece of evidence. "
                    "It does not prove the exact cause of a failure."
                ),

                main_button(
                    "EXPLORE OTHER POSSIBLE CAUSES",
                    "other_causes"
                ),

                main_button("SAVE THIS CASE", "save_case"),

                main_button(
                    "EDIT THE EVIDENCE",
                    "investigation"
                ),

                main_button(
                    "VIEW CASE HISTORY",
                    "case_history"
                ),

                main_button("BACK TO HOME", "index")
            ]
        )

    return Page(state, content)


# --------------------------------------------------
# OTHER POSSIBLE CAUSES
# --------------------------------------------------

@route
def other_causes(state: State) -> Page:
    """Allow users to explore other possible reasons for failure."""

    return Page(
        state,
        [
            Header("EXPLORE OTHER POSSIBLE CAUSES"),

            Paragraph(
                "A structure can fail for reasons beyond the force "
                "used in our calculation. Select a possible cause "
                "to learn how it could contribute to a failure."
            ),

            Paragraph("Choose a possible contributing factor:"),

            SelectBox(
                "possible_cause",
                POSSIBLE_CAUSES,
                POSSIBLE_CAUSES[0]
            ),

            main_button(
                "EXPLAIN THIS POSSIBLE CAUSE",
                "explain_cause_route"
            ),

            main_button("RETURN TO REPORT", "report"),
            main_button("BACK TO HOME", "index")
        ]
    )


@route
def explain_cause_route(
    state: State,
    possible_cause: str
) -> Page:
    """Display an explanation of the selected possible cause."""

    return Page(
        state,
        [
            Header("POSSIBLE CONTRIBUTING FACTOR"),

            Header(possible_cause),

            Paragraph(explain_cause(possible_cause)),

            Paragraph(
                "This is one possible explanation, not a confirmed "
                "cause. A real investigation would need more evidence "
                "and a professional inspection."
            ),

            main_button(
                "EXPLORE ANOTHER POSSIBLE CAUSE",
                "other_causes"
            ),

            main_button("RETURN TO REPORT", "report"),

            main_button("BACK TO HOME", "index")
        ]
    )


# --------------------------------------------------
# SAVE A CASE
# --------------------------------------------------

@route
def save_case(state: State) -> Page:
    """Save the current investigation in the evidence list."""

    if state.current_verdict.startswith("INPUT ERROR"):

        return Page(
            state,
            [
                Header("CASE NOT SAVED"),

                Paragraph(
                    "Correct the evidence before saving this case."
                ),

                main_button(
                    "RETURN TO WORKSHEET",
                    "investigation"
                )
            ]
        )

    case = Evidence(
        state.current_scenario,
        float(state.force_input),
        float(state.area_input),
        state.material_selected,
        state.current_stress,
        state.current_safety_factor,
        state.current_verdict
    )

    state.evidence_cases.append(case)

    state.selected_case = len(state.evidence_cases) - 1

    return Page(
        state,
        [
            Header("CASE FILE SAVED"),

            Paragraph(
                "Your investigation has been added to the case history."
            ),

            main_button("VIEW SAVED CASE", "case_details"),

            main_button("VIEW ALL CASES", "case_history"),

            main_button("START A NEW CASE", "new_investigation"),

            main_button("HOME", "index")
        ]
    )


# --------------------------------------------------
# CASE HISTORY
# --------------------------------------------------

@route
def case_history(state: State) -> Page:
    """List saved investigations using a loop over Evidence objects."""

    content = [
        Header("CASE HISTORY"),

        Paragraph(
            "Review the investigations saved during this session."
        )
    ]

    if len(state.evidence_cases) == 0:

        content.append(
            Paragraph(
                "There are no saved cases yet. Complete an "
                "investigation and select Save This Case."
            )
        )

    else:

        for number, case in enumerate(state.evidence_cases):

            content.append(
                Paragraph(
                    "CASE " + str(number + 1)
                    + " | " + case.scenario_name
                    + " | " + case.material
                    + " | Stress: "
                    + str(round(case.stress, 2))
                    + " psi"
                )
            )

        state.selected_case = len(state.evidence_cases) - 1

        content.append(
            main_button(
                "VIEW MOST RECENT CASE",
                "case_details"
            )
        )

    content.extend(
        [
            main_button("START A NEW CASE", "new_investigation"),
            main_button("HOME", "index")
        ]
    )

    return Page(state, content)


# --------------------------------------------------
# CASE DETAILS
# --------------------------------------------------

@route
def case_details(state: State) -> Page:
    """Show the most recently selected saved investigation."""

    if len(state.evidence_cases) == 0:

        return Page(
            state,
            [
                Header("NO SAVED CASES"),

                Paragraph(
                    "There is no investigation to display yet."
                ),

                main_button("CASE HISTORY", "case_history"),
                main_button("HOME", "index")
            ]
        )

    if (
        state.selected_case < 0
        or state.selected_case >= len(state.evidence_cases)
    ):

        state.selected_case = len(state.evidence_cases) - 1

    case = state.evidence_cases[state.selected_case]

    if case.stress == 0:

        factor_text = "Not applicable because stress is zero"

    else:

        factor_text = str(round(case.safety_factor, 2))

    return Page(
        state,
        [
            Header("SAVED CASE DETAILS"),

            Header(case.scenario_name),

            Paragraph("Material: " + case.material),

            Paragraph(
                "Force: " + str(case.force) + " pounds"
            ),

            Paragraph(
                "Area: " + str(case.area) + " square inches"
            ),

            Paragraph(
                "Calculated stress: "
                + str(round(case.stress, 2))
                + " psi"
            ),

            Paragraph(
                "Example safety factor: " + factor_text
            ),

            Header("INVESTIGATION FINDING"),

            Paragraph(case.verdict),

            Paragraph(
                "This saved result is an educational comparison, "
                "not a real structural inspection or safety certification."
            ),

            main_button("CASE HISTORY", "case_history"),

            main_button(
                "START A NEW CASE",
                "new_investigation"
            ),

            main_button("HOME", "index")
        ]
    )


# --------------------------------------------------
# NEW INVESTIGATION
# --------------------------------------------------

@route
def new_investigation(state: State) -> Page:
    """Reset the current evidence fields for a new investigation."""

    state.force_input = "10000"
    state.area_input = "10"
    state.material_selected = "Steel"
    state.current_scenario = "Building Balcony"

    state.current_stress = 0.0
    state.current_safety_factor = 0.0

    state.current_verdict = "No calculation completed yet."

    state.evidence_notes = ""
    state.investigator_name = "Investigator"

    return investigation(state)


# --------------------------------------------------
# MATERIAL REFERENCE
# --------------------------------------------------

@route
def material_info(state: State) -> Page:
    """Explain the example material strengths and formulas."""

    return Page(
        state,
        [
            Header("MATERIAL REFERENCE"),

            Paragraph(
                "Example material strengths used in this activity:"
            ),

            Paragraph("Steel: 36,000 psi"),

            Paragraph("Concrete: 4,000 psi"),

            Paragraph("Timber: 1,000 psi"),

            Paragraph(
                "These are simplified example values. Real material "
                "strength depends on material grade, condition, "
                "design, and many other factors."
            ),

            Header("FORMULAS USED"),

            Paragraph("Stress = Force / Area"),

            Paragraph(
                "Example safety factor = Material Strength / Stress"
            ),

            Paragraph(
                "Example: 10,000 pounds divided by 10 square inches "
                "equals 1,000 psi."
            ),

            main_button("START INVESTIGATION", "investigation"),

            main_button("ABOUT THIS TOOL", "about_tool"),

            main_button("HOME", "index")
        ]
    )


# --------------------------------------------------
# UNIT TESTS
# --------------------------------------------------

def test_calculate_stress() -> None:
    """Check the stress formula with different values."""

    assert calculate_stress(1000, 10) == 100
    assert calculate_stress(2000, 10) == 200
    assert calculate_stress(1000, 5) == 200


def test_calculate_safety_factor() -> None:
    """Check the safety-factor formula."""

    assert calculate_safety_factor(300, 100) == 3
    assert calculate_safety_factor(36000, 1000) == 36
    assert calculate_safety_factor(36000, 2000) == 18


def test_get_verdict() -> None:
    """Check the two possible calculation findings."""

    assert "POSSIBLE LOAD-RELATED FAILURE" in get_verdict(
        1000, 2000
    )

    assert "LOAD ALONE DOES NOT EXPLAIN" in get_verdict(
        2000, 1000
    )


def test_get_yield_strength() -> None:
    """Check the supported material strengths."""

    assert get_yield_strength("Steel") == STEEL_STRENGTH
    assert get_yield_strength("Concrete") == CONCRETE_STRENGTH
    assert get_yield_strength("Timber") == TIMBER_STRENGTH
    assert get_yield_strength("Unknown") == 0.0


def test_validate_investigation() -> None:
    """Check valid and invalid investigation information."""

    state = State(
        evidence_cases=[],
        force_input="10000",
        area_input="10",
        material_selected="Steel",
        current_scenario="Building Balcony",
        current_stress=0.0,
        current_safety_factor=0.0,
        current_verdict="",
        investigator_name="Test Investigator",
        evidence_notes="Test",
        selected_case=0
    )

    assert validate_investigation(state) == ""

    state.force_input = "hello"
    assert "must be numbers" in validate_investigation(state)

    state.force_input = "10000"
    state.area_input = "0"
    assert "greater than zero" in validate_investigation(state)


def test_explain_cause() -> None:
    """Check that possible causes have explanations."""

    assert explain_cause(
        "Water damage or corrosion"
    ) != ""

    assert explain_cause(
        "Design flaws"
    ) != ""


# --------------------------------------------------
# WEBSITE SETTINGS
# --------------------------------------------------

set_website_title(
    "Structural CSI | Building Failure Investigation"
)

set_website_style("pico")

set_site_information(
    "Structural CSI Project",
    (
        "An educational website that models a simplified structural "
        "investigation using force, area, stress, and example "
        "material strength."
    ),
    (
        "No external data sources. Example material strengths are "
        "simplified classroom values and are not engineering design values."
    ),
    (
        "Planning and project documentation are included "
        "in the project repository."
    ),
    []
)


# --------------------------------------------------
# START WEBSITE
# --------------------------------------------------

start_server(
    State(
        evidence_cases=[],
        force_input="10000",
        area_input="10",
        material_selected="Steel",
        current_scenario="Building Balcony",
        current_stress=0.0,
        current_safety_factor=0.0,
        current_verdict="No calculation completed yet.",
        investigator_name="Investigator",
        evidence_notes="",
        selected_case=0
    )
)



