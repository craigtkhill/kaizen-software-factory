---
name: sdd
description: Use whenever the user asks for a feature, a change, a fix, or anything to build. Defines complete workflow from specification through testing to implementation.
---

The workflow is defined as code in [workflow.py](workflow.py).

## Questions

Ask every `ask_user` in `workflow.py` before the first `run_skill`, on every path. The human only specifies: what to build, and how to verify it. The human does not check the result.

1. With the AskUserQuestion tool, ask "Is this a skill, an update, a prototype, or development?" with four options: `skill`, `update`, `prototype`, `development`. Each option is a separate mode.
   - For `development` only, then ask "Is this an engineering feature or a data feature?" with two options: `engineering`, `data`.
2. For `prototype` and `development`, ask "What do you want to build? Type done when finished." as a plain chat message. Do not use the AskUserQuestion tool. Wait for the reply. Repeat until the user answers `done`.
   - The user describes each requirement in their own words, one per reply. Any form is fine.
   - Never assume a requirement. After each one, ask the user about every gap in the what and the why, one question at a time in chat. Infer the why only when it is obvious from what the user said; otherwise ask why they want it. Continue until you can build it with no guesses and no gaps to fill.
   - Then write the requirement yourself as one line, `I want X so that I can Y.`, from the user's answers. Add nothing the user did not say or clearly mean.
   - Then turn the requirement into a concrete given/when/then example with real values, one for each behavior. Show it in chat and ask the user to confirm it. Correct it until the user confirms, then ask for the next requirement. The confirmed examples are how the work is verified.

     ```
     given: the starting state
     when: the user action
     then: the expected result
     ```

   - In development, each confirmed example becomes a proof, or a test when a proof does not fit, with the same values. In a prototype, the agent checks each example by hand. If the example is wrong or cannot be checked, go back to the user instead of changing it.

- Never ask for the change type. Assign the right one to each requirement yourself, and use it for the commit of that requirement.
- No `run_skill` runs until both steps are done.

## Yolo mode

The user starts yolo mode by running the skill with `yolo` and a goal, like `yolo add a --json flag`. In yolo mode, `yolo` is true and `goal` is the goal.

- Never ask the user, and never use the AskUserQuestion tool. Answer every `ask_user` from the goal. Take each requirement from the goal and write it as `I want X so that I can Y.` Infer the why only when the goal makes it obvious. Do not add behavior the goal does not ask for. Write the examples from the goal without confirmation.
- When no requirements are left, answer `done` to the requirement question.
- Keep going until the goal is complete. Decide every choice inside a skill yourself.
- Do not bypass hooks or protected files. If a change is blocked, skip it and report it at the end.
