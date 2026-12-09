# The principles, by name

Everything on [the main page](../README.md) applies an established engineering principle. I learned each one by having AI teach it to me, then reviewing it on my own against independent sources before it went into my work as a rule. This is the list: the proper name, and what it means in plain words.

## Planning the work

| Principle | In plain words |
|---|---|
| **Design doc** (a spec) | What a bigger change will do and how, written down and approved before any code |
| **Decision log** | Every decision is written down with its reasoning the day it's made, so nobody has to make it twice. Engineers keep architecture decisions this way as ADRs, architecture decision records |
| **Data model first** (schema-first design) | What the system keeps and how it links is settled before any feature is built, so every feature builds on the same tables instead of its own copy |
| **Work breakdown** | The project split into pieces small enough for one owner, one row each on the tracker |
| **Acceptance criteria** | What done looks like for each piece, agreed before work starts, so it can't be redefined at the end |
| **Single source of truth** | Each kind of fact has one home: the reasoning in the plan, the status on the tracker. Everything else points to it |
| **Traceability** | Every change names the tracker row it delivers, so any piece of work can be followed from the plan to the release |
| **Directly responsible individual** (DRI) | Each piece has exactly one owner, start to finish, so nothing falls between two |
| **Human in the loop** | Status written for a person, not a machine, so I can see the whole project and step in at any point |
| **Management by exception** | Agents make the routine calls. Only product decisions, real security risks and new spending come to me |

## Keeping the code consistent

| Principle | In plain words |
|---|---|
| **DRY** (Don't Repeat Yourself) | Every rule lives in one place, and everything else reads it from there |
| **The rule of three** | Writing something a third time means stop and give it one home, in the same change. A second copy is allowed, and flagged |
| **Duplication is cheaper than the wrong abstraction** (Sandi Metz) | Don't merge two copies too early, before you know what they really share. It's why the rule of three waits for the third |
| **Fitness functions** (drift guards) | An automatic check that fails if the code drifts from a design decision, so a cleanup stays clean |
| **Static analysis** (linting) with **custom rules** | A program reads every change and refuses known mistakes before anything runs, including rules written for mistakes we've made before |
| **Strict type checking** | The compiler refuses code whose pieces don't fit together |

## Checking the work

| Principle | In plain words |
|---|---|
| **Separation of duties** (maker and checker) | The one who builds a change never approves it |
| **Risk-based testing** | How hard a change is tested depends on what a mistake could cost |
| **Adversarial testing** (negative testing) | Tests written to break the feature, not to show it works |
| **End-to-end testing** | A real browser uses the product the way a person would |
| **Continuous integration** with **required checks** | Every change runs the checks automatically, and a failing one stops it from going live |
| **Regression guards** and **invariants** | A fixed problem becomes a check that runs on every change, so it can't come back |

## Protecting data and money

| Principle | In plain words |
|---|---|
| **Tenant isolation** through **row-level security** | The database itself keeps one customer's data from another's, not only the app's code |
| **Defence in depth** | More than one layer has to fail before data leaks |
| **Least privilege** | Each part gets only the access it needs, and no more |
| **Fail closed** | When something can't be verified, the answer is no |
| **Idempotency** | Doing the same thing twice has the same effect as doing it once, so a payment notice delivered twice is recorded once |
| **Environment separation** and **secrets management** | Test, preview and live each have their own keys, and no key is ever in the code |

## Running it live

| Principle | In plain words |
|---|---|
| **Error monitoring** | Errors on the live site are caught and turned into work, not left in a log |
| **Data minimisation** | Logs never hold more about a person than they need |
| **Triage by severity** | Each bug is sorted by how much it matters before anyone fixes it |
| **Rollback first** | When a release breaks the live site, go back to the last good version first, then find the cause |
