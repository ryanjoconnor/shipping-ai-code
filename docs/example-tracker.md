# An example tracker

This one is simplified from the tracker for [Superintelligent](https://besuper.ai)'s training platform, where executives and their teams learn to put AI and agents to work: people sign in, a company buys seats for its team, and each person earns a certificate when they finish. The pieces are real; the wording is cut down and the IDs are tidied for this page. The shape is the one my trackers use: what each tab holds, how a row is written, and who writes it. [Where the tracker fits](../README.md#leverage-trackers-and-github-actions-for-deterministic-work).

A tracker lives in a shared sheet or page, so anyone on the project can read it without opening the code. It has three tabs.

## Features

One row for every piece of work, small enough for one owner. Anything waiting on me comes first.

| Status | ID | Feature | Level | Owner | Where it stands |
|---|---|---|---|---|---|
| **Needs&nbsp;Ryan** | TEAM&#8209;006 | Who counts as at risk | shared | Team pages | Built on the team page. Waiting on me: does at risk mean behind on the work, or never started? |
| **In&nbsp;progress** | SEAT&#8209;004 | Move to a later cohort | shared | Seats | A person moves to a later cohort in the app. Not proven yet: the sales records following the move. |
| **Built** | TEAM&#8209;003 | Team dashboard | shared | Team pages | Live. An admin sees who has started and who hasn't. Not proven yet for view-only admins. |
| **Done** | PAY&#8209;001 | Pay by card | sensitive | Payments | Live and proven: paid with a test card and read back from the payment provider. |
| **Done** | SIGN&#8209;001 | One sign-in for every program | sensitive | Sign-in | Live and proven. One account reaches every program, on a phone and a laptop. |
| **Done** | CERT&#8209;001 | Certificate on completion | small | Programs | Live and proven: issued the moment a program says the person has finished. |
| **Not&nbsp;started** | MSG&#8209;002 | Welcome emails | small | Messages | Waits on my review of every automatic email. |

**How a row is written**

- **The status is the first word.** Needs Ryan, In progress, Built, Done or Not started. Built means it's live with something still to prove; Done means it's live and proven.
- **Then at most two sentences**, in words someone who has never seen the code can read: what a person can do now, and what isn't proven yet. A cell that grows into a diary gets cut back the next time the row is written; the history is in the code's own record.
- **The ID names its area**: SIGN for sign-in, PAY for payments, SEAT for seats, TEAM for a company's own pages, MSG for messages. Each piece in an area has one owner, an agent.
- **The level is set before work starts**, and it decides the checks: notes (wording only), small, shared (touches what other features use) or sensitive (near personal details or money). A sensitive piece adds tests that try to break it and a test payment.
- **The owner updates its own row in the same sitting** it starts or finishes a piece. Every change to the product names its row in its description, `Tracker feature: Team dashboard (TEAM-003)`, and an automatic check fails any change that doesn't.

## Decisions

One row for every decision I make, written the same day it's made. The plan holds the full reasoning; this tab is the list, so the next agent builds on a decision instead of reopening it.

| # | Decision | Why |
|---|---|---|
| 1 | Anyone can sign up; paying is what opens a paid program | Signing up costs nothing, and a seat is granted only by money |
| 2 | One sign-in for every program, and each program is its own app | A person keeps one account as programs are added |
| 3 | A cohort move made in the app is followed by the sales records | One place to make the change, so the two never disagree |
| 4 | Every automatic email is held until I've read it | Nothing reaches a customer before I've seen it |
| 5 | Open: does at risk mean behind, or never started? | Waiting on me. Holds TEAM-006 |

## Progress

Written once a day, after the day's releases, by the coordinator: the one agent that hands out the pieces.

- **Went live today:** Team dashboard (TEAM-003)
- **Being built:** Move to a later cohort (SEAT-004)
- **Waiting on me:** Who counts as at risk (TEAM-006)
- **Next up:** Welcome emails (MSG-002), once I've reviewed the automatic emails
- **Bugs:** each one filed as an issue and sorted: fix now, minor, or parked until before launch.
