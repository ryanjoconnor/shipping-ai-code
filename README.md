<img src="assets/hero.svg" width="100%" alt="Shipping AI Code: planned before it's built, checked before it ships. Four stages, each with the rule that holds it. Plan: every decision written down first. Track: every change names its tracker row. Build: one owner per piece, start to finish. Check: nothing ships on its builder's word.">

This section outlines how I ship using agents as a non-engineer. 

For starters, I'm leaning on 15 years of experience as an exec in software startups. That said, just because you work with engineers, doesn't make you one, so I've been learning as I go to understand the "why" behind agent decisions (often to great frustration). Over time, these learnings turned into rules and principles so every new project gets better. These principles are outlined [here](docs/principles.md) and can be used by anyone who finds them useful.

<br>

## A Snapshot

<img src="assets/line.svg" width="100%" alt="One piece of work, from a line on the tracker to the live site. Eight steps: 1 Plan, the goal and every decision, written down before any code. 2 Track, one row per piece, with a status anyone can read. 3 Brief, the goal, the limits and what done looks like. 4 Build, one agent owns it, with tests that try to break it. 5 Test, every check and test the change could break, picked by the system. 6 Review, a second AI from another company reads the code. 7 Click through, signed in as each kind of user, it does what the change lets them do. Steps 6 and 7 are marked not the builder. A hold, one of six serious problems, sends the change back to the builder. 8 Release, merged once every check passes, and its tracker row is marked done.">

<br>

## Plan the database first, then outline the features

It's not enough to know what features you want to build, you have to know how the pieces are going to relate to each other. Agents love to rebuild code in multiple places, which means the same fact in several tables. This gets you off the ground fast, but you will pay for it mightily down the road when you want to make a change and your app starts breaking for no reason. This is why you have enforce a single source of truth in your build out, so a simple name change from a user doesn't sink your whole project.

<img src="assets/database.svg" width="100%" alt="Every fact gets one home. Everything else points to it. An example, simplified from a training platform. Left, built feature by feature: three tables, Team dashboard, Certificates and Cohort moves, each keeping its own copy of a person's name and email, so a changed email leaves three answers. Right, data model first: People holds name and email, Companies a name, Programs a name and length. Seats points to a person, a company and a cohort. Cohorts points to a program. Certificates points to a seat. Change an email once, in People, and every feature shows the new one.">

<br>

## Leverage trackers and GitHub actions for deterministic work

Agents are great tools for brainstorming when you're blocked, or locking in on a very precise task. However, they rarely know the difference unless you are explicit. This is where spreadsheet trackers come in. It's a dead-simple way to translate your agent planning sessions into precise, discrete tasks that you can monitor (unless you like reading .md files). Below is a simplified tracker for [Superintelligent](https://besuper.ai)'s training platform. This keeps agents honest because every change to the product names the row it delivers, or says plainly that none fits, while GitHub's actions run automatic checks that fail if the PR doesn't name the impacted tracker row. And to make sure plans don't drift, I run scheduled checks that compare the codebase to the tracker to ensure we're on course.

<img src="assets/tracker.svg" width="100%" alt="An example tracker, simplified from the one for a training platform. One row per piece, status first, in plain words. Columns: status, id, feature, level, where it stands. Needs Ryan, TEAM-006, who counts as at risk, shared: built on the team page, waiting on me: behind on the work, or never started. In progress, SEAT-004, move to a later cohort, shared: moves in the app, not proven yet: the sales records following the move. Built, TEAM-003, team dashboard, shared: live, an admin sees who has started and who hasn't, not proven yet for view-only admins. Done, PAY-001, pay by card, sensitive: live and proven with a test card. Done, SIGN-001, one sign-in for every program, sensitive: live and proven. Done, CERT-001, certificate on completion, small: live and proven. Not started, MSG-002, welcome emails, small: waits on my review of every automatic email. Tabs: Features, Decisions, Progress.">

<br>

## Remember: coding agents are liars

You're ultimately a customer of whatever LLM you pay for, so remember that when the model gives you an answer. This gets particularly frustrating when it comes to building with agents, because they will deliver confident answers without showing the proof. The good news is AI-written code fails in a handful of predictable ways. Below are a few examples and how I solve for each:

| How AI code fails | What it looks like | My solution |
|---|---|---|
| **It says it's done when it isn't** | An agent reports success with total confidence. | **End-to-end testing, by something other than the builder.** A separate coding agent opens the product at that exact version, signs in as each kind of user and does what the change lets them do. This stops broken features from shipping and it's worked many times. |
| **Tests that test nothing** | An agent can write hundreds of tests that pass without proving anything. For example, a page hid a mandatory field that users needed to fill in, but it passed anyway because it only read the code. | **Adversarial tests.** The builder writes tests whose job is to break its own work (the wrong customer, the wrong account, a payment made twice), so a coordinating agent, not the builder, picks which tests a change must pass. |
| **The same rule, written twice** | Agents solve the problem in front of them, so a rule gets rewritten in a second place and the copies drift apart. At one point I had three copies of one rule sharing the same two bugs for months. | **DRY (don't repeat yourself), made binding by the rule of three.** The third copy of anything gets one home, in the same change, and a lint rule then fails any change that writes it anywhere else. |
| **It approves its own work** | Left alone, the agent that wrote the code is the one that says it's good. | **Separation of duties.** Claude builds. A reviewer from another AI company, or a separate automated review, reads the code against written guidelines. It can stop a release for six serious problems only: money moving wrongly, one customer seeing another's data, an exposed key, a task a person can no longer finish, a misleading message, or a skipped check. Everything else becomes a bug to fix, so a review never turns into a negotiation. |
| **Real keys, real money** | An agent holding the wrong key can charge a real card. | **Sandboxes.** Stripe's test mode, a separate test sign-in, and a test database of invented customers, rebuilt every day. Payment tests pay Stripe's real checkout page with Stripe's test card and read the result back from Stripe. Keys live outside the code, and an outside check of the full history found none in it. |

How hard a change is checked depends on what a mistake could cost. Engineers call it risk-based testing. Before work starts, each piece is given a level, from a wording change up to sensitive, and the level decides the checks. A sensitive change, anything near personal details or money, adds adversarial tests and a sandbox payment.

## After it ships

Code is a perishable item: if you do not maintain it, it will break down. Here are a few ways I use agents, software and GitHub actions to make sure the systems they run on stay healthy:

- **Errors are filed, not just logged.** Once people are using it, an error tracker turns each day's new errors on the live site into issues that an agent looks at. It may propose a fix for a cosmetic problem; anything touching money, sign-in or personal data comes to me.
- **Every bug is an issue, and the fix names it.** So every bug can be traced to the change that fixed it. In my largest codebase, four in five bugs filed are closed, three in four within a day of being filed.
- **Bugs don't block the builders.** A coordinator sorts each bug: fix now, minor, or parked until before launch. Separate agents fix them in batches, so the agents building features never stop for them.
- **Security fixes stay fixed.** Full security reviews, run by agents, with every finding re-checked in the code before it was reported. Every serious finding was fixed, and the fixes became regression guards: rules checked on every change, so a fixed problem can't quietly come back. Every night, a test tries to reach one customer's data while signed in as another.

<br>

## The bottom line

Shipping as a non-engineer is absolutely possible, but it is a process of trial and error. Failure is a huge part of that process, but if recorded well, failures can turn into a massive time savers for future projects. 

Good luck to anybody who's read this far. All of this is public, so feel free to borrow liberally from it, and drop me a line if I can ever be helpful.

Cheers,
Ryan
