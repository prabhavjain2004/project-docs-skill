# Interview

Ask in rounds of two to four questions. Skip anything already known. Stop when you could explain the product to a new developer without guessing.

## Round 1: Purpose
- What problem is this, and who has it?
- Who uses it, and what does each person need to get done?
- What is the one workflow that must work?
- What will it explicitly not do?

## Round 2: Behaviour
- Walk through the main workflow step by step. Where can it fail?
- Which roles exist, and what must each be unable to do?
- What happens when two people do the same thing at the same time?
- What can be undone, and what must never change after the fact?

## Round 3: Data and integrations
- What is stored? Which of it is personal or financial?
- Who owns each record? Can customers see each other's data?
- Which outside services are involved, and what happens when one is down?

## Round 4: Constraints
- Expected users, and how many at once at the busiest time?
- Team size, deadline, budget and skills?
- Existing stack or hosting? Legal or regional rules?
- Is there a user interface? On which devices?

## Challenge these answers

| The user says | Ask |
|---|---|
| "It should handle 50,000 users" | How many at once? Doing what, how often? |
| "We need microservices" | Which problem does one application not solve? How many people will run them? |
| "Make it secure" | What would be the worst thing to leak or change, and who might try? |
| "Admins can do everything" | Can the last admin remove themselves? Is it logged? |
| "It should be real time" | What breaks if the screen is five seconds late? |
| "We'll add payments later" | What must be true now so that later is not a rewrite? |
| "Same as <famous app>" | Which two or three behaviours do you actually mean? |

Challenge once, with a concrete consequence and a recommendation. Then accept the user's decision and record the reason.
