# Design film review cards

Use the published assignment first. These are evidence prompts and discussion anchors, not a new universal grading policy. Do not apply a gate, tester minimum, novelty requirement, or weight that students were not told about.

## Choose what to assess

| Submission | Primary evidence | Leave out unless assigned |
| --- | --- | --- |
| Early pitch or concept film | Intended experience, audience, one representative loop or task (prototype/storyboard clearly labeled), design alternatives, feasibility and proposed test | Finished build, shipped polish, actual playtest findings when not yet due |
| Gameplay demo, trailer, or focused design exercise | A visible interaction, response and outcome; fit to brief; pacing and legibility; learner choices and provenance | Whole-game judgments from a clip, novelty in a reproduction |
| Final design case study | Play/build or realistic task flow, design changelog, test observations and revisions, provenance, unresolved limits | Claims of production readiness, popularity, or personal expertise from the film alone |

## Evidence cards

| Card | What to look for | Who decides |
| --- | --- | --- |
| R1 Design process and iteration | Intended experience, alternative considered or rejected, concrete tuning decision, dated before/after, failure and resulting change | Instructor judges reasoning; agent can extract evidence |
| R2 Play or usability evidence | Outside players or target users, what they actually did vs. what they said, task or loop, consistent procedure, observed friction and resulting change | Instructor judges evidence and response; not enjoyment or survey score |
| R3 Playability and accessibility | Clear first goal, readable state, responsive input where shown, informative feedback, recoverable failure, options relevant to vision/hearing/motor/cognition | Agent can report observable examples; people validate interaction and severity |
| R4 Overall design quality | Do mechanics, dynamics and presentation serve the stated player experience? For other design, does the whole flow serve the stated user and goal? | Human panel or calibrated pairwise comparisons, only if authorized; include rationale and allow uncertainty |
| R5 Creativity and scope | What creative mode was assigned? What is the deliberate contribution? What does a simpler alternative give up? Report scope separately from quality | Instructor or qualified reviewers; no novelty penalty for instructed reproduction |
| R6 Technical execution | Distinguish shown functionality, reported tests, and verified build evidence. Document target environment, progression blockers, or fidelity differences if evidence exists | Objective checks may support instructor; film does not prove clean build or stable performance |
| R7 Authorship and provenance | Show source/license of significant assets; distinguish student, team, starter, third-party, and AI contributions. Ask for an example of directing, verifying, and correcting an output | Instructor judges understanding; evidence gaps are not misconduct |
| R8 Pitch and communication | Intended audience and experience stated early; core interaction shown; legible framing, sound and captions evidenced where relevant; edit supports message | Agent can locate evidence; instructor owns craft and audience-fit judgment |
| R9 Team contribution | If appropriate, use assigned peer/self reports and individual reflections, not speaking time, commits, or production credits alone | Instructor; never infer individual grades from group film |

For games, use **mechanics → dynamics → intended experience** as a practical explanation check, not a genre mandate. Ask what to notice: for example, the player tried a jump, missed the edge, understood why, and retried quickly. Have reviewers flag `met`, `partly`, `not met`, `not applicable`, or `cannot observe`; distinguish a blocker from cosmetic polish. Apply only accessibility checks relevant to the presented interaction, and do not claim conformance from video.

For non-game projects, substitute a target-user task for a gameplay loop, observed task completion and recovery for play observations, and a design-to-build comparison for game tuning where relevant. Trace from design frame to implementation. Audit accessibility against the relevant published requirement and actual build if independently reviewed, not the film alone.

## Applying the reference notes fairly

If the instructor explicitly adopts the supplied pitch-film weighting, it is **communication 50%, player/user evidence 20%, creativity within the brief 15%, and authorship/provenance 15%**. Other exercises and final projects use different profiles. Map each criterion to the assigned evidence type and point total before reviewing; the STEM film’s 80/20 split is not a design default. Where a property cannot be observed, record that separately from evidence required but not submitted. Apply penalties or evidence gates only under the course’s published rules.

For evaluation planning, observations by several relevant people without mid-task coaching are better than a single expert impression. An optional short experience measure such as [miniPXI](https://research.tue.nl/en/publications/569f0a11-9582-4a96-945d-b6bb07c37e15) can complement observation. Evaluate how evidence changed the design, not whether the players gave a high score. Background: [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf), [playability heuristics](https://course.ccs.neu.edu/is4300f15/ssl/pinelle-chi08.pdf), [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/why-and-how/), and [MIT Game Design assessment](https://ocw.mit.edu/courses/cms-608-game-design-spring-2014/pages/instructor-insights/assessment-design).

## Synthetic acceptance cases

- **Polished platformer pitch:** Narration promises tight controls and says friends enjoyed the game; the clip shows only a title screen and cinematic. Credit what communicates the intended experience. Mark controls/playability `cannot observe`, label praise as reported, and ask for one uninterrupted goal → action → feedback → retry sequence. Do not invent a failure or ask for a final build on a pitch assignment.
- **Faithful reproduction with an accessible cue:** A reference level adds a shape cue to a color-coded switch and shows operation with color muted. Credit the demonstrated change and label the source; don't penalize lack of originality under Model/Adapt or claim full accessibility.
- **App design case study with a difficult result:** Three target users stopped at the same form error; the student shows a revision but has not retested. Credit the observation-to-change link, name the missing retest, and recommend observing new participants complete or recover from that step. Do not present the revision as validated.
