from shared import check_if, loop, run_skill, specify_requirements

requirements = specify_requirements()

if not check_if("all dependencies are installed"):
    run_skill("install-dependencies", "Do not commit.")

with loop("Agent loop", "seconds to minutes: until every example works"):
    run_skill("prototyping")

    while not check_if("the prototype does what each example says, checked by hand"):
        run_skill("write-code")
