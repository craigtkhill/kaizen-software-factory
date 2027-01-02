from shared import build_requirement, check_if, loop, prepare_dependencies, run_skill, specify_requirements

requirements = specify_requirements()

prepare_dependencies()

with loop("Agent loop", "seconds to minutes: until the acceptance tests pass"):
    run_skill("acceptance-test")

    while not check_if("the acceptance tests pass"):
        for requirement in requirements:
            build_requirement(requirement)

        run_skill("acceptance-test")
