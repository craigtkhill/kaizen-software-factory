---
name: sdd
description: Defines complete workflow from specification through testing to implementation.
---

The workflow is defined as code in [workflow.py](workflow.py).

## Questions

Ask every `ask_user` in `workflow.py` before the first `run_skill`, on every path.

1. In one prompt with the AskUserQuestion tool, ask the development-or-skill, prototype-or-full, and engineering-or-data questions.
2. Then ask "What do you want to build? Answer as: I want X so that I can Y. Type done when finished." as a plain chat message. Do not use the AskUserQuestion tool. Wait for the reply. Repeat until the user answers `done`.
   - The user writes each requirement, one `I want X so that I can Y.` per reply. If a reply does not follow this form, ask the user to write it again in this form. Do not write, reword, or suggest it.
   - Never assume a requirement. After each one, ask the user about every gap in the what and the why, one question at a time in chat. Continue until you can build it with no guesses and no gaps to fill.
   - Then turn the requirement into a concrete given/when/then example with real values, one for each behavior. Show it in chat and ask the user to confirm it. Correct it until the user confirms, then ask for the next requirement. Skip the example for a prototype.

     ```
     given: the starting state
     when: the user action
     then: the expected result
     ```

   - Each confirmed example becomes a test, with the same values. If the example is wrong or cannot be tested, go back to the user instead of changing it.

- Ask the engineering-or-data question every time, even for a prototype.
- Never ask for the change type. Assign the right one to each requirement yourself, and use it for the commit of that requirement.
- No `run_skill` runs until both steps are done.

## Yolo mode

The user starts yolo mode by running the skill with `yolo` and a goal, like `yolo add a --json flag`. In yolo mode, `yolo` is true and `goal` is the goal.

- Never ask the user, and never use the AskUserQuestion tool. Answer every `ask_user` from the goal. The user writes the requirements: take each one from the goal in the user's words. Do not add, reword, or fill in a missing X or Y. Write the examples from the goal without confirmation.
- When no requirements are left, answer `done` to the requirement question.
- Keep going until the goal is complete. Decide every choice inside a skill yourself.
- Do not bypass hooks or protected files. If a change is blocked, skip it and report it at the end.
