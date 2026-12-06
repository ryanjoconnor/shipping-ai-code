<img src="assets/hero.svg" width="100%" alt="Shipping AI Code: planned before it's built, checked before it ships. Four stages, each with the rule that holds it. Plan: every decision written down first. Track: every change names its tracker row. Build: one owner per piece, start to finish. Check: nothing ships on its builder's word.">

The best part about coding tools is that anyone can write code. The worst part about coding tools is that anyone can write code. 

This section is meant to give a sense of how I ship using agents. To be clear - I am not a trained engineer. I leaning on 15 years of experience as an exec in early stage software companies. That experience served as a great primer, but going deeper required making a real educational investment to understand the engineering itself. And while I do not claim to be an engineer, I've worked hard to understand the "why" behind agent decisions, so every new project gets better. A lot of these learnings turned into rules and principles, which  are outlined here. 

I found myself really unprepared when it came for My 15 years as an exec in early stage software, I've worked closely with my prod and engineering counterparts to know enough to get going. However, that head start ran out quickly, and Where I did have to go deeper was the engineering itself: how code is tested, reviewed and kept consistent, and the names engineers give each practice. There, AI teaches me, then I review what it taught me on my own, against engineering talks, the builders I follow and my own reading, before any of it becomes a rule. [Every principle on this page, by its proper name](docs/principles.md).

So when coding agents got good enough to write real software, I didn't start from scratch. I run them the way those teams run. Agents write nearly all of my code. The planning, the tracking and the checks around them are mine, and they're the answer to the fair question about everything on this GitHub: how do I know any of it works?

Before an agent writes a line, the work is planned, broken into pieces and put on a tracker, one line per piece. While it builds, every change traces back to its line. And nothing ships until something other than its builder has checked it.



> **Published as a write-up.** The code behind this page is private, because it holds customer data. Every example here is described, never linked.

<img src="assets/line.svg" width="100%" alt="One piece of work, from a line on the tracker to the live site. Eight steps: 1 Plan, the goal and every decision, written down before any code. 2 Track, one row per piece, with a status anyone can read. 3 Brief, the goal, the limits and what done looks like. 4 Build, one agent owns it, with tests that try to break it. 5 Test, every check and test the change could break, picked by the system. 6 Review, a second AI from another company reads the code. 7 Click through, signed in as each kind of user, it does what the change lets them do. Steps 6 and 7 are marked not the builder. A hold, one of six serious problems, sends the change back to the builder. 8 Release, merged once every check passes, and its tracker row is marked done.">

## Plan before anything is built

Agents are fast, literal and confident. Give one a vague goal and it will build something, quickly, and it may not be what you needed. So the planning comes first, as it does on any good product team, and it's mine.

- **The plan.** What we're building, who it's for, and every decision with the reasoning behind it, kept in the same place as the code. An agent reads its section of the plan before it starts.
- **The pieces.** The plan is broken into pieces small enough for one owner, and each piece becomes a row on the tracker.
- **The brief.** Before an agent starts a piece, it gets the goal, the files it may touch, the limits, and what done looks like, which engineers call acceptance criteria. A bigger change starts as a written spec that I approve first.
- **The proof.** The plan also says how each part will be proven before a person looks at it: which tests, which sign-ins, which test payments. Set up front, "done" can't be quietly redefined at the end.

## Track features, phases and decisions

The tracker is a shared sheet or page with one row for every piece of work. Here's one, simplified from the tracker for a training platform, where people sign in, a company buys seats for its team, and each person earns a certificate:

<img src="assets/tracker.svg" width="100%" alt="An example tracker, simplified from the one for a training platform. One row per piece, status first, in plain words. Columns: status, id, feature, level, where it stands. Needs Ryan, TEAM-006, who counts as at risk, shared: built on the team page, waiting on me: behind on the work, or never started. In progress, SEAT-004, move to a later cohort, shared: moves in the app, not proven yet: the sales records following the move. Built, TEAM-003, team dashboard, shared: live, an admin sees who has started and who hasn't, not proven yet for view-only admins. Done, PAY-001, pay by card, sensitive: live and proven with a test card. Done, SIGN-001, one sign-in for every program, sensitive: live and proven. Done, CERT-001, certificate on completion, small: live and proven. Not started, MSG-002, welcome emails, small: waits on my review of every automatic email. Tabs: Features, Decisions, Progress.">

[The whole example, with its Decisions and Progress tabs, and how a row is written](docs/example-tracker.md).

The tracker does two jobs.

**It keeps people in the loop.** Each row starts with where it stands: not started, in progress, built, done, or waiting on me. Then it says, in plain words, what a person can do now and what isn't proven yet. Anything waiting on me is listed first. I can see what's done, what's moving and what's stuck without asking, and so can anyone else on the project, without opening the code. [Ad Shop](https://github.com/ryanjoconnor/ad-shop) runs on one: every piece of work from brief to launch is a row, with its stage and its next step.

**It keeps agents accountable.** An agent that starts or finishes a piece updates its row in the same sitting. In my largest codebase, every change to the product names the row it delivers, or says plainly that none fits, and an automatic check fails it otherwise. Engineers call that traceability. When I decide something, it goes into the plan and onto the tracker the same day, so the next agent builds on the decision instead of reopening it. And because a plan can go stale quietly (one once fell two weeks behind the code it described), a scheduled check now compares them and files a to-do when they disagree.

## One owner for each piece

A coordinator agent hands out the pieces. Each one gets a single owner: one agent session that takes it from its first line to its release, and is sent back to fix its own work rather than replaced. Pieces that don't touch the same files are built side by side. Pieces that overlap are built one after another. I can open any owner, watch it work and type into it at any point.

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
