# Lesson Engine design

This design is a draft. See the [repository architecture](../architecture.md#lesson-engine) for the current implementation.

## Goal

The engine needs to receive a lesson request, create the lesson plan, and return it to the caller.

## Open questions

- How will the engine receive requests and send responses? It could run independently or be packaged as code called by another service. If the engine needs to manage requests itself, it should run independently.
- How will it create the lesson plan?
  - The engine needs a prompt to tell it to create a lesson plan.
  - Could a skill define the output required in a lesson plan?
  - Could another skill break down lesson requests into steps?

## Lesson plan requirements

- Break down an entire topic into sessions with goals for each session.
- Identify all concepts that need to be taught.
- Tailor the plan to each user's learning preferences.
- Accept the target proficiency level as an input.
