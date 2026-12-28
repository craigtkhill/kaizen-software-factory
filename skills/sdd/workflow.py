from contextlib import nullcontext
from pathlib import Path


def loop(name: str, pace: str) -> nullcontext:
    """Mark a loop: one cohesive process that repeats at one pace. The diagram draws a box around it."""
    return nullcontext()


def load_skill(name: str) -> str:
    return Path(f"skills/{name}/SKILL.md").read_text()


def ask_user(question: str, options: list[str] | None = None) -> str:
    if yolo:
        choice = f" Reply with one of: {', '.join(options)}." if options else ""
        return agent.run(f"Do not ask the user. From this goal, answer, or reply done when nothing is left: {goal}\n\n{question}{choice}")

    if options:
        return select(question, options)  # the user selects one option, with the AskUserQuestion tool

    return input(f"{question} ")


def run_skill(name: str, context: str = "") -> None:
    agent.run(f"{load_skill(name)}\n\nRun the skill. {context}" + (" Do not ask the user. Decide yourself." if yolo else ""))


def check_if(statement: str) -> bool:
    reply = agent.run(f"Only check, change nothing. Is this true: {statement}? Reply true or false.")
    return reply.strip().lower() == "true"


def clarify(requirement: str) -> str:
    while not yolo and not check_if(f"the what and the why of this requirement are clear enough to build it without a guess, or the why is obvious from what the user said: {requirement}"):
        question = agent.run(f"Change nothing. Reply with one question for the user about a gap in the what or the why of this requirement. Do not suggest an answer: {requirement}")
        requirement += f"\n{question}\n{ask_user(question)}"
    return agent.run(f"Change nothing. Write this requirement as one line: I want X so that I can Y. Use only what the user said, and infer the why only when it is obvious: {requirement}")


def add_example(requirement: str) -> str:
    example = agent.run(f"Change nothing. Reply with one concrete example, with real values, for each behavior in this requirement, as three lines: given: the starting state, when: the user action, then: the expected result. Add no behavior: {requirement}")
    while not yolo and (reply := ask_user(f"{example}\n\nIs this example right? (y, or what to change)")) != "y":
        example = agent.run(f"Change nothing. Correct this example as the user says. Keep the given/when/then lines.\n\nRequirement: {requirement}\n\nExample: {example}\n\nUser: {reply}")
    return f"{requirement}\n\nExample:\n{example}"


def prepare_dependencies() -> None:
    if not check_if("all dependencies are installed"):
        run_skill("install-dependencies")

    run_skill("update-dependencies")

    if check_if("any dependencies were updated"):
        run_skill("pre-commit-hooks")

        run_skill("write-commit-message")


def assign_commit_type(requirement: str) -> str:
    return agent.run(f"Do not ask the user. Reply with only the conventional commit type (feat, fix, perf, refactor, test, docs, style, chore, ci, or build) for this requirement: {requirement}").strip()


work = ask_user("Is this a skill, an update, a prototype, or development?", ["skill", "update", "prototype", "development"])

if work == "skill":
    run_skill("create-skill")
elif work == "update":
    run_skill("update-factory")
elif work == "prototype":
    requirements = []

    with loop("Human loop", "the human specifies what to build and how to verify it"):
        while (requirement := ask_user("What do you want to build? Type done when finished.")) != "done":
            requirements.append(add_example(clarify(requirement)))

    prepare_dependencies()

    with loop("Agent loop", "seconds to minutes: until every example works"):
        run_skill("prototyping")

        while not check_if("the prototype does what each example says, checked by hand"):
            run_skill("write-code")
else:
    kind = ask_user("Is this an engineering feature or a data feature?", ["engineering", "data"])

    requirements = []

    with loop("Human loop", "the human specifies what to build and how to verify it"):
        while (requirement := ask_user("What do you want to build? Type done when finished.")) != "done":
            requirements.append(add_example(clarify(requirement)))

    prepare_dependencies()

    with loop("Agent loop", "seconds to minutes: until the acceptance tests pass"):
        if kind == "data":
            run_skill("evaluation")
        else:
            run_skill("acceptance-test")

        while not check_if("the acceptance tests or the evaluation pass"):
            for requirement in requirements:
                commit_type = assign_commit_type(requirement)

                run_skill("specifying-requirements", requirement)

                run_skill("test-driven-development", f"Turn the example into a proof, or a test when a proof does not fit. Skip it if it exists.\n\n{requirement}")

                while not check_if("the new proof or test passes"):
                    run_skill("write-code")

                if check_if("the new code has a try/except or an edge-case branch"):
                    run_skill("error-handling")

                run_skill("refactoring-code")

                while not check_if("the pre-commit hooks pass"):
                    run_skill("pre-commit-hooks")

                run_skill("write-commit-message", f"The commit type is {commit_type}.")

            if kind == "data":
                run_skill("evaluation")
            else:
                run_skill("acceptance-test")
