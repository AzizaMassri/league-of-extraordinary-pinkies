# The League of Extraordinary Pinkies — Development Plan

*Burdened with glorious shortcuts.*

## Project Overview

Develop a functional membership and dues management system
in Python for the fictional League of Extraordinary Pinkies
while practicing software development fundamentals.

Development philosophy: **Shitpost-Driven Development (SDD)**
— absurd premise, serious engineering, unwavering commitment
to the bit.

## Established Business Rules

- Monthly dues are $11.30 per qualifying pinky, inspired
  by Loki's TVA designation, L1130.
- Annual dues are $135.60 per qualifying pinky.
- No discounts apply. Members pay according to their
  qualifying pinky count.
- A qualifying pinky is the outermost digit on each hand
  or front paw.
- Rear paws and pinky toes do not qualify.
- Members with zero qualifying pinkies owe no dues.
- Mechanical appendages may qualify when they possess
  qualifying digits.
- Triple single quotes are the official League string
  syntax. Single-quoted delimiters are also permitted.
- Double-quoted string delimiters are prohibited in
  human-authored League Python code.
- Machine-generated JSON is exempt from quotation
  restrictions.

These are fictional business rules.

## Current Membership

| Member | Qualifying Pinkies |
| --- | ---: |
| Loki Odinson | 1 |
| Fenris Gator | 2 |
| Jeff the Land Shark | 2 |
| Clippy Jr. | 0 |
| DUM-E | 2 |
| Rocket Raccoon | 2 |
| Professor Hank Pym | 2 |
| Dr. Hank Pym | 2 |
| **Total** | **13** |

### Current Collective Dues

| Metric | Total |
| --- | ---: |
| Registered members | 8 |
| Qualifying pinkies | 13 |
| Monthly dues | $146.90 |
| Annual dues | $1,762.80 |

## Future Membership Expansion

The following prospective members have been approved
for future registration but have not yet been added
to the calculator.

| Prospective Member | Qualifying Pinkies |
| --- | ---: |
| Groot | 2 |
| Doctor Octopus | 6 |
| Deadpool | 2 |
| Vision | 2 |
| Ultron | 2 |
| Howard the Duck | 2 |
| Cosmo the Spacedog | 2 |
| Goose the Flerken | 2 |
| Korg | 2 |
| Miek | TBD |
| Venom | 2 |
| Mystique | 2 |
| Multiple Man | TBD |
| Thanos | 2 |
| Throg | 2 |
| Spider-Man (Peter Parker) | 2 |
| Alligator Loki | 2 |

### Membership Projection

- Current members: 8
- Prospective members: 17
- Projected total membership: 25
- Known projected qualifying pinkies: 47
- Minimum projected monthly dues: $531.10
- Minimum projected annual dues: $6,373.20

Final projections depend on the resolution of
exceptional membership cases.

### Exceptional Membership Cases

- Doctor Octopus qualifies for six pinkies, including
  his mechanical appendages.
- Miek requires further anatomical assessment.
- Venom requires clarification of shared-body
  membership rules.
- Mystique requires clarification of shapeshifting
  and qualifying pinky counts.
- Multiple Man requires clarification of duplicate
  membership and dues obligations.
- Thanos is prohibited from snapping during
  union meetings.

### Constitutional Amendment

The previous membership ban on Alligator Loki
is lifted under the following conditions:

- Fenris Gator retains exclusive status as the
  official union mascot.
- Alligator Loki cannot claim presidential authority
  based on his status as a Loki variant.
- Standard per-pinky dues apply.
- Biting fellow union members is prohibited.

## Outstanding Questions

- What additional information should membership
  records contain?
- How should new members register?
- How should duplicate registrations be prevented?
- How should exceptional membership cases be handled?
- What input validation is required?
- How should payments and outstanding balances
  be tracked?
- How should monetary values be represented to
  ensure accurate financial calculations?
- How should membership data be stored?
- How should quotation compliance be enforced
  automatically?

## Inputs, Steps, and Outputs

### Current Implementation

- **Inputs:** Member names, qualifying pinky counts,
  and the monthly per-pinky rate.
- **Steps:** Iterate through membership records,
  calculate individual monthly and annual dues,
  accumulate monthly dues, and calculate collective
  annual dues.
- **Outputs:** Individual and collective monthly
  and annual dues.

### Planned Functionality

- **Inputs:** User-entered membership information,
  qualifying pinky counts, and payment information.
- **Steps:** Register members, validate information,
  calculate dues, record payments, calculate outstanding
  balances, and store and retrieve membership records.
- **Outputs:** Membership records, individual and
  collective dues, payment records, outstanding
  balances, and validation messages.

## Test Cases

### Current Manual Testing

| Test | Expected Result | Status |
| --- | --- | --- |
| Python script execution | Successful execution | Passed |
| Zero qualifying pinkies | $0.00 monthly | Passed |
| One qualifying pinky | $11.30 monthly | Passed |
| Two qualifying pinkies | $22.60 monthly | Passed |
| Individual annual dues | Monthly dues × 12 | Passed |
| Collective monthly dues | $146.90 | Passed |
| Collective annual dues | $1,762.80 | Passed |
| Currency formatting | Two decimal places | Passed |
| Quotation compliance | Approved delimiters | Confirmed |

### Planned Testing

| Test | Expected Result |
| --- | --- |
| Six qualifying pinkies | $67.80 monthly |
| Six qualifying pinkies | $813.60 annually |
| Empty membership collection | Zero collective dues |
| Negative pinky count | Rejected |
| Invalid pinky count | Rejected |
| Empty member name | Rejected |
| Duplicate registration | Rejected |
| Valid registration | Member record created |
| Automated quotation inspection | Violations detected |
| Automated dues testing | Correct calculated values |

Automated testing has not yet been implemented.
Additional test cases will be defined as requirements
are finalized.

## Current Progress

  ✅ Create and manually run the initial three-line Python dues calculator (`calculator.py`).<br>
  ✅ Establish per-pinky dues requirements.<br>
  ✅ Create initial membership records using a list of tuples.<br>
  ✅ Implement individual monthly dues calculations.<br>
  ✅ Implement individual annual dues calculations.<br>
  ✅ Implement collective monthly dues calculations.<br>
  ✅ Implement collective annual dues calculations.<br>
  ✅ Format monetary output to two decimal places.<br>
  ✅ Manually test the current calculator.<br>
  ✅ Establish a prospective membership roster.<br>

The current calculator uses predefined membership
records. Interactive registration, payment tracking,
and persistent storage have not yet been implemented.

A local membership CSV exists as prospective test
data and is excluded from version control. The
calculator does not currently read from or write
to this file.

## Proposed Development Roadmap

- [ ] Implement interactive membership registration.
- [ ] Implement input validation.
- [ ] Define exceptional membership rules.
- [ ] Register approved prospective members.
- [ ] Separate business logic into reusable functions.
- [ ] Evaluate monetary precision and representation.
- [ ] Develop automated dues calculation tests.
- [ ] Develop an automated quotation compliance checker.
- [ ] Integrate automated checks into GitHub workflows.
- [ ] Implement persistent membership data storage.
- [ ] Implement payment tracking.
- [ ] Implement outstanding balance calculations.

JSON and CSV are potential storage formats.
No final database decision has been made.

## Future Improvements

Develop and test the Python business logic before
introducing a web framework.

Potential website pages include:

- About
- Leadership
- Constitution
- Join
- Dues
- Member Portal

No web framework or final page structure has been
selected.

## Development Practices

- Maintain one logical change per Git commit with
  imperative commit messages.
- Use feature branches, pull requests, testing,
  and meaningful documentation as appropriate.
- Distinguish proposed functionality from implemented
  and tested functionality.
- Review changes before committing.
- Test affected functionality before pushing.
- Keep public repositories free of personal contact
  information, credentials, and employer information.
- Preserve the constitutional immunity of DUM-E.

**Power to the Pinkies!**
