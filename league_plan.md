# The League of Extraordinary Pinkies --- Development Plan

*Burdened with glorious shortcuts.*

## Project Overview

Develop a functional membership and dues management system in Python for the fictional League of Extraordinary Pinkies while practicing software development fundamentals.

Development philosophy: **Shitpost-Driven Development (SDD)** --- absurd premise, serious engineering, unwavering commitment to the bit.

## Questions

-   What information should membership records contain?
-   How should members register?
-   How should pinky-based discounts and exceptional cases be handled?
-   How should payments and outstanding balances be tracked?
-   What input validation is needed?
-   How should membership data be stored?

## Established Business Rules

-   Standard annual dues are \$717, equivalent to \$59.75 per month.
-   A qualifying pinky is the outermost digit on each hand or front paw. Rear paws and pinky toes do not qualify.
-   Human-authored League Python code uses single-quoted or triple-single-quoted string delimiters. Machine-generated JSON is exempt.

## Proposed Business Rules

A possible discount is 50% of standard dues for each missing qualifying pinky. This rule and exceptional cases must be confirmed before implementation.

  Member         Qualifying pinkies   Proposed dues percentage
  ------------ -------------------- --------------------------
  Fenrir                          2                       100%
  Jeff                            2                       100%
  Rocket                          2                       100%
  Loki                            1                        50%
  Clippy Jr.                      0                         0%

These are fictional business-rule examples.

## Inputs, Steps, and Outputs

The following describes proposed functionality, not the current implementation.

-   **Inputs:** Membership information, qualifying pinky counts, standard dues, and payments.
-   **Steps:** Register members, validate information, calculate applicable discounts and dues, record payments, calculate outstanding balances, and store and retrieve membership records.
-   **Outputs:** Membership records, annual and monthly dues, payment records, outstanding balances, and validation messages.

## Test Cases

  -------------------------------------------------------------------------------------------
  Input                     Expected result         Status
  ------------------------- ----------------------- -----------------------------------------
  \$717 annual dues         \$59.75 monthly dues    Manually verified in initial calculator

  Two qualifying pinkies    100% of standard dues   Proposed

  One qualifying pinky      50% of standard dues    Proposed

  Zero qualifying pinkies   No dues                 Proposed
  -------------------------------------------------------------------------------------------

Additional test cases will be defined as requirements are finalized.

## Current Progress

-   [x] Create and manually run the initial three-line Python dues calculator (`calculator.py`).

No further software implementation is recorded.

## Proposed Development Roadmap

-   [ ] Finalize membership and discount requirements.
-   [ ] Implement pinky-based dues calculations.
-   [ ] Implement membership registration and member records.
-   [ ] Implement input validation.
-   [ ] Implement payment tracking and outstanding balances.
-   [ ] Implement persistent data storage.
-   [ ] Develop automated tests.

JSON and CSV are potential storage formats. No final database decision has been made.

## Future Improvements

Develop and test the Python business logic before introducing a web framework. Potential website pages include About, Leadership, Constitution, Join, Dues, and Member Portal. No web framework or final page structure has been selected.

## Development Practices

-   Maintain one logical change per Git commit with imperative commit messages.
-   Use feature branches, pull requests, testing, and meaningful documentation as appropriate.
-   Distinguish proposed functionality from implemented and tested functionality.
-   Keep public repositories free of personal contact information, credentials, and employer information.

**Power to the Pinkies!**
