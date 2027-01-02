from shared import build_requirement, check_if, loop, prepare_dependencies, run_skill, specify_requirements

requirements = specify_requirements()

prepare_dependencies()

with loop("Agent loop", "seconds to minutes: until the evaluation passes"):
    run_skill("evaluation")

    while not check_if("the evaluation passes"):
        for requirement in requirements:
            build_requirement(requirement)

        run_skill("evaluation")
