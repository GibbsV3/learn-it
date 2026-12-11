# Learn-it product specification

## Product and audience

Learn-it is an AI tutor for self-directed learners who arrive with a topic in mind. It helps them choose a learning goal, teaches through a conversation, and checks whether they can explain and apply what they learn. The learner can see what they have demonstrated, what remains, and where to study next.

The first release covers knowledge that can be taught and assessed through explanation, analysis, or problem solving, including topics in history, coding, mathematics, and science. The tutor helps the learner narrow a broad topic to an assessable goal. For a request centered on a hands-on skill, it can suggest a related knowledge goal the learner can study through text.

The working audience hypothesis from product discovery is that these learners rely on books or classes and study by making flashcards, rereading, or quizzing themselves. They need help choosing study techniques and deciding when their understanding is strong enough to move on.

## First release

The first release is a desktop-first browser app for individual learners. It includes signed-in setup, multiple saved topics, an adaptive text tutor, diagrams and flashcards, quizzes and exams, visible progress and prerequisite navigation, and a permanent free tier with paid subscriptions. Future directions include a separate mobile app and a spoken tutor that teaches, listens, and responds. Presentation generation is deferred.

The repository currently has a Lesson Engine smoke script and a lesson-planning draft. The app behavior described here is proposed. [Repository architecture](../architecture.md#lesson-engine) · [Lesson Engine design draft](../design-docs/lesson-engine.md)

## Learner journey

### Set up and start a topic

The learner sets the depth and target proficiency separately for each topic.

- **Depth** defines the concepts and level of detail the tutor covers. A learner studying stochastic gradient descent can choose a high-level overview or a detailed account of how it works.
- **Target proficiency** defines how well the learner wants to understand and use the material at their chosen depth. A learner can aim for high proficiency in the basics of a topic.

1. The learner signs in or creates an account before entering the setup wizard. They select a few study techniques they prefer, such as worked examples, diagrams, or recall questions.
2. For each topic, the tutor asks about the learner’s goal, chosen depth, and target proficiency. It uses conversation and diagnostic questions at that depth to establish what the learner already understands. A learner may also upload a PDF, such as a textbook chapter, or add reference links.
3. Learn-it builds a roadmap for the goal and chosen depth, and uses the baseline to recommend a starting point. The roadmap groups the concepts and prerequisites into milestones and sessions with explicit objectives. For example, a plan for introductory statistics might aim for the learner to explain what a confidence interval means and interpret one for an unfamiliar dataset.
4. The learner sees the roadmap and begins a short text lesson. The tutor gives them something to explain or try, reviews their response, and shows their next step. The first visit should let the learner experience this loop and see the work that remains.

### Study, review, and resume

- Selectable milestone tabs in a persistent left sidebar show each milestone’s status and the recommended next step. The main workspace switches among the text lesson, a quiz or exam, and review. The learner can return to the conversation after assessment.
- The tutor leads a back-and-forth lesson, answers questions, and generates diagrams and flashcards when useful. The learner can also open saved flashcards for a topic from their home screen and study them between lessons.
- When the tutor has a quiz or exam ready, the learner can start it or leave it ready for later. On submission, the workspace shows the result and the tutor reviews the answers with the learner. If the result reveals a gap, the tutor reteaches the relevant material and offers more practice and another attempt.
- Home shows the learner’s topics, their progress, and where to resume each one. A returning learner can resume from their saved lesson or assessment, open a deferred assessment, revisit past feedback, and review flashcards.

### Understand the roadmap

Every topic shows how many milestones the learner has passed and what remains, including any assessment needed to finish. Show the current milestone, items ready for assessment, and items that need review. Progress reflects recorded evidence from assessments.

Complex topics also have an interactive, left-to-right prerequisite graph. Connections run from a prerequisite to its dependent topic or milestone. Selecting a group opens a smaller graph or its milestone list. Progress and prerequisite relationships are available through a keyboard-operable list as well, with status labels the learner can read independently of color.

## Assessment and advancement

- **Milestone quizzes** assess the concepts in a milestone at the chosen depth. The passing threshold is between **70% and 90%**, weighted by the learner’s target proficiency and by how important the milestone is to the broader topic. Show the threshold before the quiz and explain the result afterward. A passing result updates milestone progress and the tutor’s recommendation.
- **Exams** cover groups of milestones. The proposed topic completion rule requires a passing exam covering the agreed objectives and evidence that the learner meets their target proficiency in both explanation and application. The learner explains key ideas accurately in their own words at the chosen depth, as if teaching someone else, and applies them to a fresh problem or scenario. The application task can be part of the exam. The learner answers independently and receives tutor feedback afterward. Each demonstration must meet its own criterion. When the learner meets the completion standard, show what they demonstrated and keep their review materials available.
- **Readiness and learner choice** guide the recommended path. If a prerequisite is unattempted or below its threshold, the tutor identifies the gap, explains why it matters, and prominently recommends studying or retrying it first. The learner can still deliberately open the dependent milestone at any time through an explicit **Continue anyway** action. The prerequisite keeps its recorded status and remains visible in progress and recommendations.

Explanation prompts can support understanding, and transfer from practice varies with the task. These findings inform the proposed completion check. Calibrate its rubric with examples across subjects before using it to make proficiency claims. [Self-explanation meta-analysis](https://link.springer.com/article/10.1007/s10648-018-9434-x) · [Review of transfer to new tasks](https://sc-pan.github.io/pdf/PR_2018.pdf)

## Teaching strategy and sources

- Start with evidence-informed strategies suited to the material. Examples include recalling ideas from memory, revisiting them across sessions, alternating worked examples with independent problems, and explaining reasoning. Pair diagrams with text where a visual representation helps. Classroom evidence informs these defaults. Their effectiveness in Learn-it will be evaluated in the pilot. [What Works Clearinghouse practice guide](https://ies.ed.gov/ncee/WWC/PracticeGuide/1) · [2026 meta-analysis of classroom practice strategies](https://link.springer.com/article/10.1007/s10648-026-10225-5)
- Combine the learner’s stated preferences with the baseline, the techniques the tutor has used, and how the learner responds. Track which approaches are followed by stronger independent performance and favor techniques that work well for the learner and suit the material. Use evidence-informed defaults when the learner is new or evidence is sparse. The tutor can change its approach after a missed concept and revisit the choice as more evidence comes in.
- Support both a topic-only start and learning from learner-provided sources. Lessons show references for factual material and indicate which come from the learner’s materials. If a source is unavailable, identify it and let the learner retry, replace it, or proceed with available references. The tutor should flag unsupported claims.

## Accounts, saved work, and subscriptions

- Save each topic’s goal, depth, target proficiency, and baseline with the learner’s account. Keep their preferences, references, roadmaps, conversations, study materials, attempts, feedback, and progress with the same account. Saved work is private to the account and can be retrieved on a return visit.
- Offer a permanent free tier with limits. Paid tiers increase tutor usage and the number of concurrent active topics. A working design assumption is that the free allowance covers the setup wizard, first roadmap, and one lesson with feedback.
- Let the learner see their tier, usage, and topic slots, and manage their subscription. When a limit is reached, name the limit and show the relevant next step, such as waiting for the allowance to refresh or upgrading. The proposed limit behavior keeps saved material available for review and lets the learner pause an active topic to free a slot.
- If plan generation, tutoring, or grading is delayed or fails, show the state and preserve the learner’s inputs and last saved work. Each requested action can yield a single result, including after a retry. Any applicable usage is counted once.

## Success measures

**Primary outcome** Learners demonstrate that they can explain and apply what they set out to learn. In a pilot, measure the share of learners who start their first pilot topic below their target proficiency and reach it in both explanation and application within the study window. Include all eligible starts in the denominator. Use comparable tasks at intake to establish the baseline and fresh, independently answered tasks at the end. Match tasks to the goal and chosen depth, and judge performance against the target proficiency.

**First-session signal** Ask learners who viewed a roadmap and received first-lesson feedback how confident they are that continuing will help them meet their goal. Track how many learners reached that point and how many responded. Review confidence alongside the learner’s demonstrated progress.

For the pilot, use goals that can be completed within a defined window and include both straightforward plans and plans with multiple prerequisites. Have subject reviewers check a sample of generated lessons, questions, sources, and scored responses for accuracy, alignment to the objective, and fair scoring. Set the cohort, window, sample, and success target before running the pilot. Use the results to decide whether to expand the pilot or iterate on teaching and assessment.

## Acceptance scenarios for app design

| Starting point | Action | Expected experience |
| --- | --- | --- |
| A new learner enters with a topic | They sign in, select study preferences, choose their goal, depth, and target proficiency, and establish a baseline | They see milestones, a recommended starting point, and how far they have to go. A first lesson gives feedback on something they try. |
| Two learners choose the same depth and different target proficiency levels for a topic | They start a quiz for the same milestone | Both quizzes cover the concepts at the chosen depth. Each passing threshold uses the learner’s own target proficiency and the milestone’s importance. |
| A learner is studying a topic with several prerequisite branches | They open the roadmap and select a branch | The graph shows dependencies from left to right. The learner can inspect the branch and its milestones using the graph or a keyboard-operable list. |
| An assessment is ready | The learner defers it and returns later | The assessment is marked ready and can be opened from the topic. The lesson position stays saved. |
| A learner scores 75% on a milestone that requires 85% | They review their result and consider what to do next | The tutor explains the gaps, reteaches, and offers a retry. Progress shows the milestone needs more work. |
| A learner opens a dependent milestone before meeting a prerequisite | They choose to continue after the tutor recommends review | The dependent milestone opens. The roadmap continues to show the prerequisite and its recorded readiness. |
| A learner has passed the topic exam | They submit their explanation and application responses | If both meet the rubric, the topic is marked complete and shows evidence of proficiency. Otherwise, it stays in progress and the tutor recommends targeted practice. |
| A returning learner has several topics and saved study materials | They open home | They can resume the intended topic, revisit earlier feedback, and open saved flashcards. |
| A learner reaches a tier limit | They attempt more tutoring or try to start another active topic | They see which limit applies and their options. They can still review saved material. |
| A plan or assessment result fails to load | The learner retries | The app recovers the request with the original inputs and shows a single resulting plan or graded attempt. |

## Decisions to confirm

- **Assessment calibration.** Use representative topics and scored responses to confirm how target proficiency and milestone importance map to thresholds, when a diagnostic or exam result can satisfy a milestone, and what exam and completion rubrics work across subjects.
- **Subscription allowances.** Confirm the free first-lesson allowance, the tutor usage unit and refresh schedule, active topic counts, pricing, and what happens to active topics when a learner moves to a lower tier.
- **Source handling.** Confirm supported upload limits, how materials guide the scope of teaching, and how the tutor handles conflicting or incomplete references.
- **Pilot and launch.** Choose the initial audience and access model, the study window, and the target for demonstrated learning.
