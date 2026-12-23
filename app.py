# idk what i am doing 7/19/2026
from flask import Flask, abort, redirect, render_template

app = Flask(__name__)

PROJECTS = [
    {
        "slug": "vertical-suspension-test-rig", "clickable": True,
        "name": "Vertical Suspension Test Rig",
        "role": "Dynamics Engineer",
        "date": "December 2025 – June 2026",
        "image": "vertical_test_rig_render.jpg", "image_fill": True,
        "design_one": "Round_Design.png",
        "design_two": "Suspension_Test_Rig.png",
        "design_three": "vertical_sus_linkages.png",
        "overview": "Conceptual Vertical Suspension Test Rig to simulate external bumps on aluminum track beam",
        "purpose": "During my time at UCI HyperXite, we did not have a method to validate suspension responses. We had validated our responses by writing equations of motion and entering those equations into our existing Simulink model. As our timeline neared its end, I looked for new ways to help the team and took the initiative to 3D model a vertical suspension test rig that would react to different external forces and read the spring-damper compression.",
        "why": ["Create a repeatable way to compare test data against simulation results.", "Give future generations a method of physical testing."],
        "design_p1": "Using already in-house materials, I went the route to use round shafts to hold one metal plate at the top of the suspension system, and the other having free movement to oscillate. However I realized that creating a perfect fit for the metal plate to move smoothly would pose an issue.",
        "design_p2": "So my next design is taking a page out of our braking system and using linear rails mounted to metal bases to guide vertical oscillation. The pneumatic actuator would simulate an external bump and the wheel would experience force upwards to oscillate.",
        "design_p3": "Lastly, I added guide linkages at each side of the test rig to ensure constriction of vertical oscillations.",
        "roadblocks": [
            {"title": "Timeline", "text": "Unfortunately, this only reached the design phase as I did not have enough time to finalize the design & hardware."},
            {"title": "Measurement plan", "text": "The early draft needed a clearer approach for sensors, data capture, and repeatable loading."}
        ],
        "result": "A complete mechanical concept and a clear handoff package for a future team to refine, manufacture, and validate.",
        "lessons": ["Ask for feedback as much as you can. I believe if I asked for help earlier I would have at least built part of a physical system.", "Work in tandem with hardware and measurement plan. This would be helpful when passing the design along to the next team."],
    },
    {
        "slug": "lateral-suspension-system", "clickable": True,
        "name": "Lateral Suspension System",
        "role": "Dynamics Engineer",
        "date": "July 2025 – June 2026",
        "image": "lateral_sus_render.jpg", "image_fill": True,
        "design_one": "torsion_design.png",
        "design_two": "hx_lateral_suspension.png",
        "design_three": "final_lateral_sus.png",
        "overview": "Spring-Damper Suspension Linkage System that prevents yaw movement for a 100+ kg Hyperpod",
        "purpose": "Redesign the HyperPod 11 lateral suspension so the pod stays guided along the I-beam track while accommodating expected yaw movement.",
        "why": ["Optimize more oscillation on the pod to improve mechanical advantage.", "Create a design that can be tuned as real test data becomes available."],
        "design_p1": "For HX 11, we wanted a complete redesign of the lateral suspensions. The past suspension system was too stiff which meant more force being exerted onto the chassis. Thus we first tried to change the type of spring we would use — a torsion spring.",
        "design_p2": "However, that posed a few problems such as assembly, mounting, and strength. So we decided to pivot back to a spring-damper system, but choose less stiff springs so the suspension would absorb more external forces.",
        "design_p3": "Once we decided on the design, unfortunately during purchasing we were given longer spring-dampers than requested. We did not have enough time to reorder, so we pivoted to a singular spring-damper with the same stiffness.",
        "roadblocks": [
            {"title": "Creativeness", "text": "When given the task to make a complete redesign, we struggled to creatively come up with a unique design that balanced optimization and effectiveness."},
            {"title": "Incorrect Order", "text": "During purchasing our spring-dampers, we received the incorrect size. Purchasing earlier would help compensate for any mis-orders."}
        ],
        "result": "A final lateral suspension was implemented and posed no issues on the Hyperpod.",
        "lessons": ["It's okay to redesign. Ensure that you have leeway for any modifications needed.", "Design parameters should remain adjustable when the system is still being validated."],
    },
    {
        "slug": "bell-crank-lateral-suspension", "clickable": True,
        "name": "Bell Crank Lateral Suspension",
        "role": "Dynamics Engineer",
        "date": "July 2025 – July 2026",
        "image": "HX_BELL_CRANK.png",
        "design_one": "bellcrank_one.png",
        "design_two": "bellcrank_two.png",
        "design_three": "bellcrank_three.png",
        "overview": "Conceptual Bell Crank Lateral Suspension System to prevent yaw movement for a 100+ kg Hyperpod",
        "purpose": "Explore a bell-crank mechanism that translates lateral pod motion into controlled spring-and-damper travel, providing a more compact and tunable suspension alternative.",
        "why": ["Use leverage geometry to package the suspension in a compact area.", "Provide an alternative to a direct acting suspension layout."],
        "design_p1": "I first got the idea of a bell crank from looking at F1 car suspensions. My first iteration of design, I had misproportioned the parts so the bell crank was way too small compared to the linkages.",
        "design_p2": "From there I increased the bell crank size, however my issue was finding the right size where it could fit in the margins of space that was given to me and optimizing the rotation of the bell crank.",
        "design_p3": "The final design was a good sized bell crank and to compensate to getting a bigger spring-damper that I would be able to buy on the market, I angled the spring-damper so that it would align better in compression when hitting an external bump.",
        "roadblocks": [
            {"title": "Motion ratio", "text": "Small changes to pivot locations significantly affected force and travel, so the geometry needed repeated checks. Lots of hand calculations"},
            {"title": "Complexity", "text": "The final geometry had to stay realistic for the task, and at this time I did not feel confident in my hand calculations to ensure that the concept worked."}
        ],
        "result": "A documented suspension concept that demonstrated the relationship between linkage geometry and system behavior, providing a strong foundation for potential future teams to build on.",
        "lessons": ["Mechanism geometry should be checked with both sketches and physical constraints.", "A design is stronger when the analysis and manufacturing plan develop together."],
    },
    {
        "slug": "mars-rover-wheel-hub", "clickable": True,
        "name": "Mars Rover Wheel Hub",
        "role": "Dynamics Engineer",
        "date": "September 2025 – December 2025",
        "image": "LEGACY_Wheel_Hub.png",
        "design_one": "before.png",
        "design_two": "LEGACY_Wheel_Hub.png",
        "design_three": "weight-web.jpg",
        "overview": "Wheel Hub with Drive Motor Housing and Aluminum Sheet Metal for connection to Rocker Bogie Suspension System",
        "purpose": "Create a robust wheel-hub concept for a Mars rover that supports expected loading while integrating the wheel and drive hardware into a manufacturable package.",
        "why": ["Execute drive during terrain competition traversals.", "Make it manufacturable & changeable to independent steering."],
        "design_p1": "I was coming in with a design that had already been made, however my task was to switch the connection from PVC pipes to aluminum sheet metal.",
        "design_p2": "Thus I collaborated with my team lead to make an aluminum sheet metal shape that would help connect to the drive motor housing and create a connection to the rocker bogie suspension system.",
        "design_p3": "The final design incorporated standoffs to increase the strength of the sheet metal as it would hold up a 50+ pound mars rover.",
        "roadblocks":[
            {"title": "3D Printing Treads", "text": "3D Printing the treads from TPU held a huge problem with our design as our 3D printer could not handle the amount of tpu being displaced and putting the tread on top of a wheel frame posed difficult due to its stiffness."},
            {"title": "Timeline", "text": "Unfortunately this design did not make it to the fabrication process as the year ended and a new team took over the responsibility. However the design was used as an influence to more new designs."}],
        "result": "A wheel-hub design that served its intent with being compatible with tank steering capabilities and structural integrity.",
        "lessons": ["Communicate when you need help. There was a time where I stayed up until 4am designing when in reality I just needed some feedback.", "Design for its purpose, sometimes overdesigning can kill the product."],
    },
    

    {
        "slug": "remote-controlled-cargo-drone", "clickable": True,
        "name": "Remote-Controlled Cargo Drone",
        "role": "Mechanical Engineer",
        "date": "December 2024 – May 2025",
        "image": "fep_remote_drone.png",
        "design_one": "fep_remote_drone.png",
        "design_two": "fep_remote_drone.png",
        "design_three": "fep_remote_drone.png",
        "overview": "Quadcopter with claw attachment capable of lifting small payloads through a gripper mechanism",
        "purpose": "Design the base frame for a precision cargo drone that can be fitted with a claw to pick up payloads.",
        "why": ["Provide a stable mechanical foundation for the flight and payload systems.", "Build confidence with CAD, integration, and team-based design decisions."],
        "design_p1": "The initial frame concept used a simple cross-arm layout sized around the motor mounts and battery placement. We compared different frame concepts, including True X, Box and Hybrid layouts.",
        "design_p2": "The final design incorporates all the necessary electrical components while staying under our target weight.",
        "design_p3": "Lastly, we integrated the claw into the design at the finish line of the project.",
        "roadblocks": [
            {"title": "Manufacturing", "text": "Most, if not all, of the manufacturing was additive manufacturing (3D printing). I had to print many prototypes because our tolerancing wasn't up to our standard, and failed prints set our timeline back further."}
        ],
        "result": "A successful drone: it flew and picked up the payloads at the competition. Our team also won the Sponsor's Choice award out of 3 teams.",
        "lessons": ["Account for potential manufacturing delays in your timeline. Most of our last-minute stress came from failed or messy prints that led to unusable fits."],
    },
    {
        "slug": "mobile-gestured-robotic-arm", "clickable": True,
        "name": "Mobile Gestured Robotic Arm",
        "role": "Mechanical Engineer",
        "date": "December 2023 – June 2024",
        "image": "Mobile_Gestured_Robotic_Arm.png",
        "design_one": "Mobile_Gestured_Robotic_Arm.png",
        "design_two": "Mobile_Gestured_Robotic_Arm.png",
        "design_three": "Mobile_Gestured_Robotic_Arm.png",
        "overview": "2DOF Robotic Arm compatible with a designed chassis and end-effector, tasked to assist the end-effector pick up small payloads and drop them into the chassis compartments",
        "purpose": "Design a two-joint robotic arm that could mount to a team-built chassis and work with an end effector developed by other members to pick up and store small payloads.",
        "why": ["Translate a motion requirement into a functional mechanical system.", "Learn the fundamentals of collaborative CAD and physical prototyping as a first-year engineering student."],
        "design_p1": "This was my very first engineering project. The initial concept focused on defining the two degrees of freedom and sizing the link lengths to reach the required workspace. Early sketches helped establish the joint positions relative to the chassis mounting point.",
        "design_p2": "As the chassis and end-effector designs matured, the arm geometry was adjusted to match their interface dimensions. Joint housings were modeled in SOLIDWORKS and revised multiple times as the team refined the overall system layout.",
        "design_p3": "The final arm incorporated two pivot joints with defined travel limits and a mounting bracket sized to the chassis connection. The link proportions were chosen to balance reach, stiffness, and the manufacturing constraints of the team's available tools.",
        "roadblocks": [
            {"title": "Integration", "text": "The arm design had to remain compatible with evolving chassis and end-effector designs, requiring frequent check-ins with other subteam members."},
            {"title": "First-time learning curve", "text": "Learning CAD conventions and mechanism design simultaneously made iteration essential — nearly every part was redesigned at least once."}
        ],
        "result": "A functional two-joint robotic arm that successfully integrated with the chassis and end-effector, completing payload pickup and storage tasks during the final demonstration.",
        "lessons": ["Start simple, then iterate with evidence — overcomplicating the first design wastes time.", "Good team projects depend on clear interface dimensions and shared deadlines established early."],
    },
]

CARD_METADATA = {
    "vertical-suspension-test-rig": {"concepts": ["Suspension test rigs"], "softwares": ["SOLIDWORKS"]},
    "lateral-suspension-system": {"concepts": ["Spring-damper systems", "Damping ratios"], "softwares": ["SOLIDWORKS", "MATLAB / Simulink"]},
    "bell-crank-lateral-suspension": {"concepts": ["Spring-damper systems", "Damping ratios"], "softwares": ["SOLIDWORKS", "MATLAB / Simulink"]},
    "mars-rover-wheel-hub": {"concepts": ["Sheet-metal FEA", "Drive motor housings", "Wheel-material selection"], "softwares": ["SOLIDWORKS"]},
    "remote-controlled-cargo-drone": {"concepts": ["Drone mechanics"], "softwares": ["SOLIDWORKS"]},
    "mobile-gestured-robotic-arm": {"concepts": ["Arm mechanics"], "softwares": ["SOLIDWORKS"]},
}

TEAMS = {
    "vertical-suspension-test-rig": "UCI HyperXite",
    "lateral-suspension-system": "UCI HyperXite",
    "bell-crank-lateral-suspension": "UCI HyperXite",
    "mars-rover-wheel-hub": "UCI Legacy Robotics",
    "remote-controlled-cargo-drone": "FUSION Engineering Project",
    "mobile-gestured-robotic-arm": "FUSION Engineering Project",
}

for project in PROJECTS:
    project.update(CARD_METADATA[project["slug"]])
    project["team"] = TEAMS[project["slug"]]
    # Unique draft images in order, so pages with one picture don't repeat it three times.
    drafts = []
    for img in (project["design_one"], project["design_two"], project["design_three"]):
        if img not in drafts:
            drafts.append(img)
    project["drafts"] = drafts

PROJECTS_BY_SLUG = {p["slug"]: p for p in PROJECTS}

# Experience timeline on the home page, newest first.
EXPERIENCE = [
    {
        "org": "TTM Technologies",
        "logo": "TTM_LOGO.png",
        "roles": [("Process Engineering Intern", "Summer 2026")],
        "summary": "Learned the dry and wet processes behind rigid printed circuit board manufacturing, "
                   "and led four process-improvement initiatives to raise production and quality and cut scrap.",
        "skills": ["PCB manufacturing", "Design of Experiments", "Ignition Automation"],
        "projects": [],
    },
    {
        "org": "UCI HyperXite",
        "logo": "HX.png",
        "roles": [("Braking Engineer", "2026 – Present"), ("Dynamics Engineer", "2025 – 2026")],
        "summary": "Senior design team that designs, builds and assembles a high-speed hyperpod running on a linear "
                   "induction motor over an aluminum I-beam track. Now reducing weight and redundant parts in the braking "
                   "system and designing a braking test rig for future teams. Before that, designed the HX 11 "
                   "spring-damper lateral suspension in SOLIDWORKS, modeled it in MATLAB/Simulink, and drew up a "
                   "concept vertical suspension test rig.",
        "skills": ["Spring-damper linkages", "Pneumatic & gas spring systems", "SOLIDWORKS", "MATLAB / Simulink"],
        "projects": ["lateral-suspension-system", "vertical-suspension-test-rig", "bell-crank-lateral-suspension"],
    },
    {
        "org": "UCI Legacy Robotics",
        "logo": "LEGACY.png",
        "roles": [("Drone Team Lead", "2025 – 2026"), ("Dynamics Engineer", "2024 – 2025")],
        "summary": "Senior design team that builds a Mars rover for the University Rover Challenge, competing against "
                   "50+ universities. Recruited and led a team of six to design, manufacture and assemble a large FPV "
                   "drone for competition. Before that, designed the rover's tank-steering wheel hub in aluminum sheet "
                   "metal, then an independent steering mechanism for the next year's team.",
        "skills": ["Drone mechanics", "Sheet metal design", "Team leadership"],
        "projects": ["mars-rover-wheel-hub"],
    },
    {
        "org": "FUSION Engineering Project",
        "logo": "FEP.png",
        "roles": [("Project Advisor", "2025 – 2026"), ("Drone Engineer", "2024 – 2025"), ("Arm Engineer", "2023 – 2024")],
        "summary": "A yearly hands-on project for FUSION at UCI members. Advised two project directors running a program "
                   "and competition for 50+ people with three industry representatives. Earlier, modeled a cargo drone "
                   "frame with 2D drawings, and in my first year designed and built a 2-DOF robotic arm.",
        "skills": ["Arm mechanics", "Drone mechanics", "Mentoring"],
        "projects": ["remote-controlled-cargo-drone", "mobile-gestured-robotic-arm"],
    },
]

for job in EXPERIENCE:
    job["project_links"] = [PROJECTS_BY_SLUG[slug] for slug in job["projects"]]

# Skills chart on the home page: one tab per category, each with skill groups
# (parent card) and the specific skills under them (child cards).
# Skills that link to a certificate (file in static/), shown as a "Certificate" link under the name.
CERTIFICATES = {"Lean Six Sigma White Belt": "LSS_White_Belt_Certificate.pdf"}

SKILL_TREE = [
    {
        "key": "pde", "name": "Product Design Engineering",
        "blurb": "Taking a product from concept to a tested, manufacturable design.",
        "groups": [
            {"name": "Concept & Design", "skills": ["Concept development", "Design iteration", "Design reviews", "Housing & enclosure design"]},
            {"name": "CAD & Documentation", "skills": ["SOLIDWORKS assemblies", "2D drawings", "Tolerancing", "Sheet metal design"]},
            {"name": "Materials & Manufacturability", "skills": ["Material selection", "Design for manufacturing (DFM)", "Design for 3D printing"]},
            {"name": "Prototyping & Validation", "skills": ["3D-printed prototypes", "Machined prototypes", "FEA validation", "Test plans & reports"]},
        ],
    },
    {
        "key": "mech", "name": "Mechanical Engineering",
        "blurb": "Designing, analyzing and prototyping parts, mechanisms and assemblies.",
        "groups": [
            {"name": "CAD", "skills": ["SOLIDWORKS (parts, assemblies, drawings)", "2D drawings", "Tolerancing"]},
            {"name": "Analysis & Simulation", "skills": ["ANSYS FEA", "SOLIDWORKS FEA", "Hand calculations", "MATLAB / Simulink"]},
            {"name": "Prototyping", "skills": ["3D printing", "Machining (mills & lathes)", "Mechanical assembly"]},
            {"name": "Programming & Data", "skills": ["Python", "Arduino (C++)", "LabVIEW", "Excel"]},
        ],
    },
    {
        "key": "mfg", "name": "Manufacturing Engineering",
        "blurb": "Building parts, testing them, and improving how production lines run.",
        "groups": [
            {"name": "Process Improvement", "skills": ["PCB manufacturing", "Design of Experiments", "Root cause analysis", "Lean Six Sigma White Belt"]},
            {"name": "Testing & Validation", "skills": ["Test plans & reports", "Validation testing (OQ/PQ)", "Calipers & micrometers"]},
            {"name": "Fabrication", "skills": ["Machining (mills & lathes)", "Metal & wood machinery", "3D printing", "Mechanical assembly"]},
            {"name": "Automation & Data", "skills": ["Ignition Automation", "Python", "LabVIEW", "Excel"]},
        ],
    },
]


def _initials(name):
    """Short badge text for a skill card, e.g. 'Design of Experiments' -> 'DoE', 'SOLIDWORKS' -> 'SW'."""
    special = {"SOLIDWORKS (parts, assemblies, drawings)": "SW", "ANSYS FEA": "AN", "SOLIDWORKS FEA": "SWF",
               "Excel": "Ex", "Python": "Py", "MATLAB / Simulink": "ML", "Design of Experiments": "DoE", "CAD": "CAD",
               "Lean Six Sigma White Belt": "LSS", "PCB manufacturing": "PCB", "3D printing": "3D", "2D drawings": "2D",
               "Prototyping": "Pr", "Fabrication": "Fab", "Tolerancing": "Tol", "Hand calculations": "HC",
               "Machining (mills & lathes)": "Mc", "Mechanical assembly": "MA", "Arduino (C++)": "Ar", "LabVIEW": "LV",
               "Root cause analysis": "RCA", "Test plans & reports": "TP", "Validation testing (OQ/PQ)": "VT",
               "Calipers & micrometers": "CM", "Metal & wood machinery": "MW", "Ignition Automation": "IA",
               "Concept & Design": "CD", "CAD & Documentation": "CAD", "Materials & Manufacturability": "MM",
               "Prototyping & Validation": "PV", "Concept development": "CD", "Design iteration": "DI", "Design reviews": "DR",
               "Housing & enclosure design": "HE", "SOLIDWORKS assemblies": "SW", "Sheet metal design": "SM",
               "Material selection": "MS", "Design for manufacturing (DFM)": "DFM", "Design for 3D printing": "D3D",
               "3D-printed prototypes": "3D", "Machined prototypes": "MP", "FEA validation": "FEA"}
    if name in special:
        return special[name]
    words = [w for w in name.replace("&", " ").replace("/", " ").split() if w[0].isalnum()]
    return "".join(w[0].upper() for w in words[:2])


for cat in SKILL_TREE:
    for group in cat["groups"]:
        group["badge"] = _initials(group["name"])
        group["entries"] = [{"name": sk, "badge": _initials(sk), "cert": CERTIFICATES.get(sk)} for sk in group["skills"]]
    cat["count"] = len({sk for g in cat["groups"] for sk in g["skills"]})


# The two projects with renders lead the belt.
FEATURED = ["lateral-suspension-system", "vertical-suspension-test-rig", "mars-rover-wheel-hub"]


@app.route("/work")
def work():
    return render_template("projects.html", projects=PROJECTS)


@app.route("/projects")
def projects():
    # Old address for the Work page.
    return redirect("/work", code=301)


@app.route("/projects/<slug>")
def project_detail(slug):
    project = PROJECTS_BY_SLUG.get(slug)
    if project is None:
        abort(404)
    return render_template("project_details.html", project=project)


@app.route("/")
def home():
    # Featured projects lead the conveyor belt, then the rest in their usual order.
    ordered = [PROJECTS_BY_SLUG[slug] for slug in FEATURED] + [p for p in PROJECTS if p["slug"] not in FEATURED]
    return render_template("home.html", belt=ordered, skill_tree=SKILL_TREE)


@app.route("/about")
def about():
    return render_template("connect.html")


@app.route("/connect")
def connect():
    # Old address for the About page.
    return redirect("/about", code=301)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
