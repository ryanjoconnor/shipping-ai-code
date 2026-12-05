# An example tracker

This tracker is invented. It's for an imaginary app that fitness studios use to sell classes, and every row, name and number in it is made up. The shape is the one my real trackers use: what each tab holds, how a row is written, and who writes it. [Where the tracker fits](../README.md#track-every-piece-line-by-line).

A tracker lives in a shared sheet or page, so anyone on the project can read it without opening the code. It has three tabs.

## Features

One row for every piece of work, small enough for one owner. Anything waiting on me comes first.

| Status | ID | Feature | Level | Owner | Where it stands |
|---|---|---|---|---|---|
| **Needs&nbsp;Ryan** | PAY&#8209;004 | Refunds by the studio | sensitive | Payments | Built and tested with sandbox payments. Waiting on me: can a studio refund after class has started? |
| **In&nbsp;progress** | BOOK&#8209;007 | Waiting list | shared | Booking | A member can join the list. Not proven yet: the offer that goes out when a spot opens. |
| **In&nbsp;progress** | ADMIN&#8209;002 | A studio's class schedule | shared | Studio admin | A studio can add a weekly class. Not proven yet: moving one class without moving the rest. |
| **Built** | BOOK&#8209;003 | Cancel a booking | shared | Booking | Live. A member can cancel up to two hours before class. Not proven yet on a phone. #418 |
| **Built** | MSG&#8209;001 | Booking confirmation email | small | Messages | Live. A member gets the email within a minute. Not proven yet in Outlook. #415 |
| **Done** | PAY&#8209;001 | Buy a class pack | sensitive | Payments | Live and proven: paid with Stripe's test card and read back from Stripe. #402 |
| **Done** | SIGN&#8209;002 | Sign in with an email code | small | Sign-in | Live and proven. A member signs in without a password, on a phone and a laptop. #391 |
| **Done** | BOOK&#8209;001 | Book a class | shared | Booking | Live and proven. Two members booking the last spot at once: one gets it, the other is told. #388 |
| **Not&nbsp;started** | MSG&#8209;003 | Reminder the night before | small | Messages | Next for the Messages owner. |
| **Not&nbsp;started** | ADMIN&#8209;005 | A studio's own price list | shared | Studio admin | Waits on PAY-004. |
| **Not&nbsp;started** | BOOK&#8209;009 | Book for a friend | shared | Booking | Parked until the waiting list is proven. |

**How a row is written**

- **The status is the first word.** Needs Ryan, In progress, Built, Done or Not started. Built means it's live with something still to prove; Done means it's live and proven.
- **Then at most two sentences**, in words someone who has never seen the code can read: what a person can do now, and what isn't proven yet. Then the last change that touched it. A cell that grows into a diary gets cut back the next time the row is written; the history is in the code's own record.
- **The ID names its area**: SIGN for sign-in, BOOK for booking, PAY for payments, MSG for messages, ADMIN for the studio's own screens. One owner, an agent, builds each area.
- **The level is set before work starts**, and it decides the checks: notes (wording only), small, shared (touches what other features use) or sensitive (near personal details or money). A sensitive piece adds tests that try to break it and a sandbox payment.
- **The owner updates its own row in the same sitting** it starts or finishes a piece. Every change to the product names its row in its description, `Tracker feature: Waiting list (BOOK-007)`, and an automatic check fails any change that doesn't.

## Decisions

One row for every decision I make, written the same day it's made. The plan holds the full reasoning; this tab is the list, so the next agent builds on a decision instead of reopening it.

| # | When | Decision | Why |
|---|---|---|---|
| 1 | Week&nbsp;1 | Members sign in with a code by email, never a password | No password to forget, leak or reset |
| 2 | Week&nbsp;1 | Each studio is paid through its own Stripe account | The money never sits with us |
| 3 | Week&nbsp;2 | A booking can be cancelled up to two hours before class | What studios already allow, so nothing new to explain |
| 4 | Week&nbsp;3 | The waiting list offers a spot to one person at a time, for 30 minutes | Fair to the person next in line, and no spot is booked twice |
| 5 | Open | Can a studio refund after a class has started? | Waiting on me. Holds PAY-004 |

## Progress

Written once a day, after the day's releases, by the coordinator: the one agent that hands out the pieces.

- **Went live today:** Cancel a booking (BOOK-003), Booking confirmation email (MSG-001)
- **Being built:** Waiting list (BOOK-007), A studio's class schedule (ADMIN-002)
- **Waiting on me:** Refunds by the studio (PAY-004)
- **Next up:** Reminder the night before (MSG-003), then A studio's own price list (ADMIN-005) once PAY-004 is decided
- **Bugs:** each one filed as an issue and sorted: fix now, minor, or parked until before launch. Four in five of this week's are already fixed.
