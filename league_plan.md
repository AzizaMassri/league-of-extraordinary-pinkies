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
- Projected annual dues are $135.60 per currently
  assessed qualifying pinky.
- Annual dues projections are estimates, not fixed
  annual payment obligations.
- No discounts apply. Members pay according to their
  qualifying pinky count.
- A qualifying pinky is the outermost digit on each hand
  or front paw.
- Rear paws and pinky toes do not qualify.
- Members with zero qualifying pinkies owe no dues
  and do not receive payment notices.
- Mechanical appendages may qualify when they possess
  qualifying digits.
- Triple single quotes are the official League string
  syntax. Single-quoted delimiters are also permitted.
- Double-quoted string delimiters are prohibited in
  human-authored League Python code.
- Machine-generated JSON is exempt from quotation
  restrictions.
- Registration names must contain at least one alphabetic
  character. Leading, trailing, and repeated internal
  whitespace is normalized.
- Duplicate full names are rejected without regard to case.
  Distinct names may represent distinct variants; identity
  verification is not implemented.
- Pinky counts must be non-negative integers.
- Invalid interactive input is retried. Detected invalid
  stored data or registration filesystem errors terminate
  the program rather than proceeding with dues calculations.
- Qualifying pinky counts are assessed on the 11th
  of every month, the official dues collection date.

These are fictional business rules.

### Temporary PCEP Constitutional Exemption

During PCEP preparation, the official triple-quote preference
is temporarily suspended. Ordinary single-quoted strings are
required for single-line string literals. Triple single quotes
are reserved for multiline strings and docstrings. Actual
comments use `#`, not standalone string literals.

The prohibition on double-quoted string delimiters and the
machine-generated JSON exemption remain unchanged.

After PCEP certification, the League's original quotation
convention may be reinstated through a separate, reviewed
code change. Use Find and Replace with preview rather than
an unrestricted replacement of every single quote, and test
that calculator behavior remains unchanged.

The calculator syntax conversion is complete. Manual
regression testing confirmed that payment notices and
financial totals remained unchanged at the time of conversion.

## Development Environment

- Python 3.12 or later is required for the current
  f-string quotation syntax.
- Python 3.15.3 is the currently tested version.
- VS Code is used for development and debugging.
- PowerShell is used for terminal operations.
- Git and GitHub are used for version control.
- Local VS Code settings are intended to remain
  outside version control.

## Current Membership

| Member | Qualifying Pinkies |
| --- | ---: |
| Loki Odinson | 1 |
| Fenris Gator | 2 |
| Jeff the Land Shark | 2 |
| Clippy Jr. | 0 |
| Professor Hank Pym | 2 |
| Dr. Hank Pym | 2 |
| Rocket Raccoon | 2 |
| DUM-E | 2 |
| Groot | 2 |
| **Total** | **15** |

### Current Collective Dues

| Metric | Total |
| --- | ---: |
| Registered members | 9 |
| Dues-paying members | 8 |
| Qualifying pinkies | 15 |
| Monthly dues | $169.50 |
| Annual dues | $2,034.00 |

## Future Membership Expansion

The following prospective members have been approved
for future registration but have not yet been added
to the calculator.

| Prospective Member | Qualifying Pinkies |
| --- | ---: |
| Doctor Octopus | 6 |
| Deadpool | 2 |
| Vision | 2 |
| Ultron | 2 |
| Howard the Duck | 2 |
| Cosmo the Spacedog | 2 |
| Goose the Flerken | 2 |
| Korg | 2 |
| Miek | 0 |
| Venom | 2 |
| Mystique | Variable (min 2) |
| Multiple Man | Variable (min 2) |
| Thanos | 2 |
| Throg | 2 |
| Spider-Man (Peter Parker) | 2 |
| Alligator Loki | 2 |
| Mobius M. Mobius | 2 |

### Membership Projection

- Current members: 9
- Prospective members: 17
- Projected total membership: 26
- Minimum projected qualifying pinkies: 51
- Minimum projected monthly dues: $576.30
- Minimum projected annual dues: $6,915.60

Actual dues may exceed these projections depending
on qualifying pinky counts on the collection date.

### Exceptional Membership Cases

- Doctor Octopus qualifies for six pinkies, including
  his mechanical appendages.
- Miek has zero qualifying pinkies and is exempt
  from dues.
- Venom incurs dues for one shared physical body.
- Mystique must pay for a minimum of two qualifying
  pinkies. Additional qualifying pinkies present on
  the dues collection date incur additional dues.
- Multiple Man incurs dues for all qualifying pinkies
  across his bodies present on the dues collection date.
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
- How should member identity and existing-record duplicates
  be verified beyond full-name comparison?
- How should monthly pinky assessments be recorded
  and exceptional membership rules enforced?
- What additional stored-data validation is required?
- How should payments and outstanding balances
  be tracked?
- How should monetary values be represented to
  ensure accurate financial calculations?
- What longer-term storage and recovery strategy is appropriate?
- How should quotation compliance be enforced
  automatically after PCEP certification?

## Inputs, Steps, and Outputs

### Current Implementation

- **Inputs:** The tracked `members.csv` file with `name,pinkies`
  columns, interactive member name and pinky count, and the
  monthly per-pinky rate.
- **Steps:** Load CSV rows into membership dictionaries;
  validate the header, row lengths and pinky counts; normalize
  and validate the new name; reject duplicate full names;
  validate the new pinky count; append the validated record
  to CSV before adding it to the in-memory list; calculate
  individual and collective dues, skipping exempt members.
- **Outputs:** One new persistent membership record per
  successful run, validation or file-error messages, individual
  payment notices, and collective monthly and annual dues.

### Planned Functionality

- **Inputs:** Additional membership and payment information.
- **Steps:** Apply exceptional membership rules, record payments,
  calculate outstanding balances, and improve storage reliability.
- **Outputs:** Payment records, outstanding balances, and
  expanded membership management information.

## Test Cases

### Current Manual Testing

| Test | Expected Result | Status |
| --- | --- | --- |
| Python script execution | Successful execution | Passed |
| Zero qualifying pinkies | No dues owed | Passed |
| Zero-dues notices | Notice skipped | Passed |
| One qualifying pinky | $11.30 monthly | Passed |
| Two qualifying pinkies | $22.60 monthly | Passed |
| Individual annual dues | Monthly dues × 12 | Passed |
| Original roster monthly dues | $146.90 | Passed |
| Original Roster annual dues | $1,762.80 | Passed |
| Currency formatting | Two decimal places | Passed |
| Dictionary refactoring | Correct dues | Passed |
| Triple-quote compliance | Original convention | Suspended |
| PCEP syntax conversion | Single-quoted strings | Previously passed; review pending |
| Regression testing | Output unchanged | Passed |
| Six qualifying pinkies | $67.80 monthly / $813.60 annually | Passed |
| Valid registration | Member record created | Passed |
| Invalid or negative interactive pinky count | Rejected and retried | Passed |
| Empty, whitespace-only, numeric or punctuation-only name | Rejected | Passed |
| Name with letters and digits | Accepted | Passed |
| Name whitespace normalization | Normalized | Passed |
| Duplicate name, case and whitespace variants | Rejected | Passed |
| CSV loading | Existing records loaded | Passed |
| CSV append | Existing records preserved; new row saved | Passed |
| Missing CSV | Error and termination | Passed |
| Completely empty CSV | Error and termination | Passed |
| Non-integer or negative stored count | Error and termination | Passed |
| Incorrect header | Error and termination | Passed |
| Missing or extra columns | Error and termination | Passed |
| Missing write destination directory | Error; test roster unchanged | Passed |
| Final successful test registration | 13 members, 27 pinkies; $305.10 monthly / $3,661.20 annually | Passed |

The CSV and registration experiments used temporary test data.
The final test roster is not the official membership roster.

The original quotation convention was verified before
its temporary suspension. Earlier syntax testing covered
the string literals and f-strings.
New error messages include double-quoted literals; full quotation
compliance has not been reverified.

Docstrings are not currently used by the calculator.

### Planned Testing

| Test | Expected Result |
| --- | --- |
| Header-only CSV | Confirm intended empty-roster policy |
| Existing invalid or duplicate names | Define and test validation |
| Other CSV read errors | Define and test handling |
| Partial-write failure | Define and test recovery |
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
  ✅ Manually test the initial calculator.<br>
  ✅ Establish a prospective membership roster.<br>
  ✅ Convert membership tuples to dictionaries.<br>
  ✅ Update membership order.<br>
  ✅ Suppress payment notices for exempt members.<br>
  ✅ Upgrade the Python development environment.<br>
  ✅ Standardize string delimiters for PCEP preparation.<br>
  ✅ Complete manual calculator regression testing.<br>
  ✅ Implement interactive registration and input retries.<br>
  ✅ Validate names and pinky counts.<br>
  ✅ Prevent duplicate full-name registrations.<br>
  ✅ Load and append membership records using CSV.<br>
  ✅ Handle missing and completely empty membership files.<br>
  ✅ Validate CSV headers, column counts and stored pinky counts.<br>
  ✅ Handle registration filesystem failures.<br>
  ✅ Complete manual CSV integration testing.<br>
  ✅ Include the initial membership CSV in version control.<br>
  ✅ First permanent member registration completed
  successfully (Groot).<br>
  ✅ Clarify registration prompts for administrator-managed registration.<br>
  ✅ Define exceptional membership rules.<br>
  ✅ Establish monthly assessment and annual dues
  projection policies.<br>
  ✅ Rename calculator.py to membership.py to reflect
  expanded membership management functionality.

The calculator now loads membership dictionaries from
`members.csv` and saves one validated new registration per
successful run. The initial roster is included in the repository
so a fresh clone can run without manually creating a CSV.
Local roster changes require a separate Git commit and push to
be published. Only fictional membership data belongs in the
public CSV.

### Known Limitations

- Existing CSV names and duplicate records are not validated.
- Full-name comparison does not establish member identity.
- A header-only CSV is accepted; its intended policy is unresolved.
- Read errors other than a missing file may be unhandled.
- Strict CSV parsing and partial-write recovery are not implemented.
- Automated tests, payment tracking and outstanding balances
  are not implemented.

## Proposed Development Roadmap

- [x] Implement interactive membership registration.
- [x] Implement initial registration and CSV input validation.
- [x] Define exceptional membership rules.
- [ ] Implement exceptional membership rules.
- [ ] Implement monthly pinky assessments.
- [ ] Register approved prospective members.
- [ ] Separate business logic into reusable functions.
- [ ] Evaluate monetary precision and representation.
- [ ] Develop automated dues calculation tests.
- [ ] Review reinstatement of the original quotation
  convention after PCEP certification.
- [ ] Develop an automated quotation compliance
  checker after PCEP certification.
- [ ] Integrate automated checks into GitHub workflows.
- [x] Implement persistent membership data storage using CSV.
- [ ] Improve stored-data validation and file recovery.
- [ ] Implement payment tracking.
- [ ] Implement outstanding balance calculations.

CSV is the current storage format.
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
- Keep local editor settings outside version control.
- Keep public repositories free of personal contact
  information, credentials, and employer information.
- Preserve the constitutional immunity of DUM-E.

**Power to the Pinkies!**
