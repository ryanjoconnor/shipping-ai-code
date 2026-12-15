<img src="assets/hero.svg" width="100%" alt="Shipping AI Code: planned before it's built, checked before it ships. Four stages, each with the rule that holds it. Plan: every decision written down first. Track: every change names its tracker row. Build: one owner per piece, start to finish. Check: nothing ships on its builder's word.">

This section outlines how I ship using agents as a non-engineer. 

For starters, I'm leaning on 15 years of experience as an exec in software startups. That said, just because you work with engineers, doesn't make you one, so I've been learning as I go to understand the "why" behind agent decisions (often to great frustration). Over time, these learnings turned into rules and principles so every new project gets better. These principles are outlined [here](docs/principles.md).

<br>

## A Snapshot

<img src="assets/line.svg" width="100%" alt="One piece of work, from a line on the tracker to the live site. Eight steps: 1 Plan, the goal and every decision, written down before any code. 2 Track, one row per piece, with a status anyone can read. 3 Brief, the goal, the limits and what done looks like. 4 Build, one agent owns it, with tests that try to break it. 5 Test, every check and test the change could break, picked by the system. 6 Review, a second AI from another company reads the code. 7 Click through, signed in as each kind of user, it does what the change lets them do. Steps 6 and 7 are marked not the builder. A hold, one of six serious problems, sends the change back to the builder. 8 Release, merged once every check passes, and its tracker row is marked done.">

## Plan the database first

It's not just enough to know what features you want to build, you have to know how the pieces are going to relate to each other. Agents love to rebuild code in multiple places, or store the same fact in several tables. This gets you off the ground fast, but you will pay for it mightily down the road when you want to make a change and realize the app stores that info in several different places. 

Agents are great tools for brainstorming when you're blocked, or locking in on a very precise task. However, they rarely know the difference unless you are explicit. This is where spreadsheet trackers come in. It's a dead-simple way to translate your agent planning sessions into precise, discrete tasks for building that you can monitor along the way. Here's a simplified tracker for [Superintelligent](https://besuper.ai)'s training platform:

<img src="assets/tracker.svg" width="100%" alt="An example tracker, simplified from the one for a training platform. One row per piece, status first, in plain words. Columns: status, id, feature, level, where it stands. Needs Ryan, TEAM-006, who counts as at risk, shared: built on the team page, waiting on me: behind on the work, or never started. In progress, SEAT-004, move to a later cohort, shared: moves in the app, not proven yet: the sales records following the move. Built, TEAM-003, team dashboard, shared: live, an admin sees who has started and who hasn't, not proven yet for view-only admins. Done, PAY-001, pay by card, sensitive: live and proven with a test card. Done, SIGN-001, one sign-in for every program, sensitive: live and proven. Done, CERT-001, certificate on completion, small: live and proven. Not started, MSG-002, welcome emails, small: waits on my review of every automatic email. Tabs: Features, Decisions, Progress.">

- **Features: one row per piece of work.** Each piece is small enough for one agent to own, and its row says in plain words what a person can do now and what isn't proven yet. "Team dashboard" is Built, not Done: it's live, but not yet proven for view-only admins. The level, set before work starts, decides how hard a piece is checked: "Pay by card" is sensitive, so it's done only when a test card pays and the payment provider confirms it.
- **Decisions: every call I make, the day I make it.** "Anyone can sign up; paying is what opens a paid program." The full reasoning sits in the plan, next to the code, so the next agent builds on a decision instead of reopening it. An open question holds its piece: "Who counts as at risk" waits on me to say whether that means behind on the work, or never started.
- **The database comes first.** Before any feature is built, the plan settles what the system keeps and how it links: a company has a team, a team has seats, a seat belongs to one person in one cohort. Engineers call this the data model. The database pieces are the first rows on the tracker, and every row says what it depends on, so no feature is built on a table that isn't settled. I learned this one the hard way. My marketing system grew one tool at a time, and each tool kept its own copy of the same records. A single ad went by a different name in every tool, agents kept the copies in step by hand, and whenever one copy missed an update, something broke. I had it rebuilt on one shared database, and now every new tool starts with its tables, agreed before anyone designs a screen.

[The whole example, every tab, and how a row is written](docs/example-tracker.md). [Ad Shop](https://github.com/ryanjoconnor/ad-shop) runs on the same kind of tracker, from brief to launch.

The tracker also keeps agents honest. Every change to the product names the row it delivers, or says plainly that none fits, and an automatic check fails it otherwise. Engineers call that traceability. And because a plan can go stale quietly (one once fell two weeks behind the code it described), a scheduled check compares them and files a to-do when they disagree.

## One owner for each piece

A coordinator agent hands out the pieces. Each one gets a single owner: one agent session that takes it from its first line to its release, and is sent back to fix its own work rather than replaced. The owner starts with a brief: the goal, the files it may touch, and what done looks like, which engineers call acceptance criteria. A bigger change starts as a written spec that I approve first. Pieces that don't touch the same files are built side by side. Pieces that overlap are built one after another. I can open any owner, watch it work and type into it at any point.

The agents bring me three kinds of decision and nothing else: a product decision that matters, a real security risk, or new spending. Everything else they decide and do, and every decision is written down where the next agent will read it.

## Nothing ships on its builder's word

AI-written code fails in a handful of predictable ways, and every one of them has happened to me. Each now has a check that doesn't depend on the agent that wrote the code.

**It says it's done when it isn't.** An agent reports success with total confidence, so the builder never decides it's finished. A separate checker opens the product at that exact version, signs in as each kind of user and does what the change lets them do. That's end-to-end testing, by something other than the builder. On its second day, it stopped a change where a form never saved anything. The code review had missed it.

**Tests that test nothing.** An agent can write hundreds of tests that pass without proving anything. Once, a page hid a box people needed to fill in, and hundreds of tests passed, because they read the page's code instead of using it. So the builder writes adversarial tests, whose job is to break its own work (the wrong customer, the wrong account, a payment made twice), and the system, not the builder, picks which tests a change must pass.

**The same rule, written twice.** Agents solve the problem in front of them, so a rule gets rewritten in a second place and the copies drift apart. Once, three copies of one rule shared the same two bugs for months. The principle is DRY, don't repeat yourself, and the rule of three makes it binding: the third copy of anything gets one home, in the same change, and a lint rule then fails any change that writes it anywhere else.

**It approves its own work.** So the reviewer is never the builder, the principle engineers call separation of duties. Claude builds. A reviewer from another AI company, or a separate automated review, reads the code against written guidelines. A review can stop a release for six serious problems only: money moving wrongly, one customer seeing another's data, an exposed key, a task a person can no longer finish, a misleading message, or a skipped check. Everything else it finds becomes a bug to fix, so a review never turns into a negotiation.

**Real keys, real money.** An agent holding the wrong key can charge a real card. So testing happens in sandboxes: Stripe's test mode, a separate test sign-in, and a test database of invented customers, rebuilt every day. Payment tests pay Stripe's real checkout page with Stripe's test card and read the result back from Stripe. Keys live outside the code, and an outside check of the full history found none in it.

How hard a change is checked depends on what a mistake could cost. Engineers call it risk-based testing. Before work starts, each piece is given a level, from a wording change up to sensitive, and the level decides the checks. A sensitive change, anything near personal details or money, adds adversarial tests and a sandbox payment.

## After it ships

- **Errors are filed, not just logged.** Once people are using it, an error tracker turns each day's new errors on the live site into issues that an agent looks at. It may propose a fix for a cosmetic problem; anything touching money, sign-in or personal data comes to me.
- **Every bug is an issue, and the fix names it.** So every bug can be traced to the change that fixed it. In my largest codebase, four in five bugs filed are closed, three in four within a day of being filed.
- **Bugs don't block the builders.** A coordinator sorts each bug: fix now, minor, or parked until before launch. Separate agents fix them in batches, so the agents building features never stop for them.
- **Security fixes stay fixed.** Full security reviews, run by agents, with every finding re-checked in the code before it was reported. Every serious finding was fixed, and the fixes became regression guards: rules checked on every change, so a fixed problem can't quietly come back. Every night, a test tries to reach one customer's data while signed in as another.

## What it cost to get here

I over-built it first. For two weeks, my largest codebase ran a heavier system: team leads, a merger, a control room and a crowd of reviewers in the cloud. When I had it measured, four in five merged changes were to the process, not the product.

So I cut it back to what's on this page, and wrote down the rule that replaced it: simplicity is a requirement, and no new tool or procedure goes in where an existing one, or a manual step, will do. Within days, four in five merged changes were product again.

## What an outside check found

Before writing this page, I had a separate agent check fresh copies of the code the way a senior engineer would: compile it, run its checks and tests, search its whole history for keys, and read the riskiest code by hand. Its verdict: "A senior engineer would not call this slop." Everything compiles under TypeScript's strictest setting and passes its lint with no errors, fewer than two places in every 10,000 lines opt out of type checking, and no key, password or private file appears anywhere in the history.

No person reads every line. That's the trade I made, and the reason the planning and the checks have to be this strict.

## My part

I own the plan. I decide what gets built, what each system must do and what it must refuse, and I set every rule on this page. The tracker is how I see all of it at once, and where I step in.

[Every principle behind this page, by its proper name](docs/principles.md).

## What carries over

- **Plan before code.** An agent with a clear brief and written acceptance criteria builds the right thing. An agent with a vague goal builds something.
- **The tracker is the contract.** Every change traces to a line, and every line says plainly what's proven and what isn't.
- **The builder never grades its own work.** A second model reads the code, and a second run uses the product the way a person would.
- **Stop for the serious few, file the rest.** A short, written list of what can stop a release keeps review from becoming a negotiation.
- **A rule that matters is code.** A lint rule, a required check, a test. A reminder in a document is where a rule goes to be forgotten.
- **Measure the process too.** The system that checks the work can grow until it is the work.
