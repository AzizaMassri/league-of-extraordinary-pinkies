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
  by Loki's TVA designation (L1130).
- Projected annual dues are $135.60 per qualifying pinky at the current assessment.
- Projected annual dues are estimates, not fixed
  payment obligations.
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
- Names entered during registration must contain at least one
  alphabetic character. Leading and trailing whitespace is removed, and internal
  whitespace is reduced to single spaces.
- Duplicate full names are rejected without regard to case
  during registration and CSV loading. Stored names are
  not normalized or checked for alphabetic characters.
  Distinct names may represent distinct variants; identity
  verification is not implemented.
- Pinky counts must be non-negative integers.
- Invalid interactive input is rejected, and the user is
  prompted to try again. Detected invalid stored data or registration file-system
  errors cause the program to terminate rather than continue
  with dues calculations.
- League policy requires qualifying pinky counts to be assessed
  on the 11th of every month, the official dues collection date.
  This schedule is not yet automated.

These are fictional business rules.

### PCEP Constitutional Exemption — Retired

The temporary quotation exemption used during PCEP preparation
ended following successful certification on December 28, 2026.
The original League quotation convention has been restored in
`membership.py` (commit `c531ce6`).

The conversion preserved string values, f-string expressions,
apostrophes, and empty strings. Source review and manual regression
testing revealed no unintended behavioral changes. All eight
planned file-related error tests produced the expected messages.
Not every error exit code was independently verified.

Use `#` for comments; standalone string literals are not comments.
The machine-generated JSON exemption remains unchanged.

## Development Environment

- Python 3.12 or later is required for the current f-string
  quotation syntax.
- VS Code is used for development and debugging.
- PowerShell is used for terminal operations.
- Git and GitHub are used for version control.
- Local VS Code settings should remain outside version control.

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
| Peter Quill | 2 |
| Scott Lang | 2 |
| **Total** | **19** |

### Current Collective Dues

| Metric | Total |
| --- | ---: |
| Registered members | 11 |
| Dues-paying members | 10 |
| Qualifying pinkies | 19 |
| Monthly dues | $214.70 |
| Projected annual dues | $2,576.40 |

## Future Membership Expansion

The following prospective members are planned for future
registration but have not yet been added to the official
membership roster. Administrative appointments do not constitute
registration. New pinky counts are provisional until assessed.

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
| Wong | 2 |
| Madisynn | 2 (provisional) |
| Miss Minutes | 0 |
| JARVIS | 0 (provisional) |
| FRIDAY | 0 (provisional) |
| Nebula | 2 (provisional) |

### Membership Projection

- Current members: 11
- Prospective members: 23
- Projected total membership: 34
- Minimum projected qualifying pinkies: 61
- Minimum projected monthly dues: $689.30
- Minimum projected annual dues: $8,271.60

These estimates assume the provisional counts above and the
minimum counts for variable membership cases. Actual dues may
change following assessments on the collection date. Wong and
Miss Minutes have been registered experimentally, not officially.

### Exceptional Membership Cases

- Doctor Octopus qualifies for six pinkies, including those on
  his mechanical appendages.
- Miek has zero qualifying pinkies and is exempt
  from dues.
- Venom owes dues for one shared physical body.
- Mystique must pay for a minimum of two qualifying
  pinkies. Any additional qualifying pinkies present on the dues
  collection date are also assessed.
- Multiple Man incurs dues for all qualifying pinkies
  on all of his bodies present on the dues collection date.
- Thanos is prohibited from snapping during
  union meetings.

### Constitutional Amendment

The previous membership ban on Alligator Loki
has been lifted under the following conditions:

- Fenris Gator retains exclusive status as the
  official union mascot.
- Alligator Loki cannot claim presidential authority
  based on his status as a Loki variant.
- Standard per-pinky dues apply.
- Biting fellow union members is prohibited.

## Future Union Administration

The following appointments expand the fictional administration.
They do not change the official membership roster or imply that
administrative roles, permissions, or departmental software have
been implemented. Existing administrative positions remain intact.

### Treasury Department

| Member | Position |
| --- | --- |
| Wong | Director of the Treasury |
| JARVIS | Financial Controller |
| Vision | Chief Financial Auditor |
| Mobius M. Mobius | Financial Compliance Officer |
| Nebula | Dues Collection Officer |

The Treasury is intended to oversee the League's finances.
JARVIS maintains the books, Vision independently verifies the
figures, Mobius reviews discrepancies and compliance, and Nebula
oversees dues collection. Wong directs the department.

Possible development directions include:

- Financial reporting and reconciliation of individual dues with
  collective statistics, including independent calculation checks.
- Accurate monetary representation, payment records, and accounting.
- Audit trails, discrepancy reporting, and financial compliance checks.
- Outstanding balances, overdue notices, and collection reports.
- A Treasury reporting interface or dashboard when appropriate.

The current statistics report is a starting point, not an audit
system. Projected dues are not evidence of payments received.

### Other Future Administrative Appointments

| Member | Position | Possible development directions |
| --- | --- | --- |
| Madisynn | Director of Events | Event scheduling, calendars, and member notifications |
| Miss Minutes | Director of Records and Compliance | Recordkeeping, assessment schedules, deadlines, and audit logs |
| FRIDAY | Proposed Director of IT Operations and Security | Access controls, logging, backups, deployment, and recovery |

Miss Minutes' broader records responsibilities complement Mobius's
financial compliance role. DUM-E retains his existing Temporary
Infrastructure position and constitutional immunity.

### Planning Scope

These departmental ideas are exploratory, not finalized software
requirements. Titles and responsibilities may evolve as development
continues. No implementation order, architecture, database, web
framework, permissions model, or delivery deadline has been chosen
for these departments. Development will proceed incrementally as
relevant concepts are learned and requirements become clearer.

## Outstanding Questions

- What additional information should membership
  records contain?
- How should member identities be verified beyond full-name
  comparison?
- How should monthly pinky assessments be recorded
  and exceptional membership rules enforced?
- What additional stored-data validation is required?
- How should payments and outstanding balances
  be tracked?
- How should monetary values be represented to
  ensure accurate financial calculations?
- What longer-term storage and recovery strategy is appropriate?
- How should quotation compliance be enforced
  automatically?

## Inputs, Steps, and Outputs

### Current Implementation

- **Inputs:** The membership CSV (configured as `members.csv`),
  with the header `name,pinkies`; administrator menu selections;
  interactive member names and pinky counts; and the monthly
  per-pinky rate.
- **Steps:** `load_members(csv_file)` reads the CSV, validates its header,
  row lengths, and pinky counts, rejects duplicate full names,
  and returns a list of membership dictionaries. A single
  `csv_file` variable supplies the filename to both loading and
  registration. The roster is loaded once at startup. The
  administrator menu repeats until exit:
  1. Register a new member and display updated individual dues
     and collective statistics.
  2. View member statistics without modifying the CSV.
  3. View individual member dues without modifying the CSV.
  4. Exit normally.

  Invalid selections return to the menu. Registration normalizes
  and validates names, rejects duplicates, and validates counts
  before appending to the CSV and the in-memory list.
  `calculate_dues()` returns individual dues records and collective
  monthly and projected annual totals without printing. It starts
  with a fresh total and skips members with zero qualifying pinkies.
  `calculate_stats()` reuses those calculations and returns five
  collective statistics. `display_dues()` prints individual payment
  notices; `display_stats()` prints the collective statistics.
- **Outputs:** Zero or more new membership records saved per run,
  validation or file error messages, individual payment notices,
  and collective statistics: counts of registered members, dues-paying
  members, and qualifying pinkies, plus monthly and projected annual dues.

### Planned Functionality

- **Inputs:** Additional membership and payment information.
- **Steps:** Apply exceptional membership rules, record payments,
  calculate outstanding balances, and improve storage reliability.
- **Outputs:** Payment records, outstanding balances, and
  expanded membership management information.

Future departmental functionality may build on these capabilities.
See Future Union Administration for exploratory directions.

## Test Cases

### Manual Testing History

| Test | Expected Result | Status |
| --- | --- | --- |
| Python script execution | Successful execution | Passed |
| Zero qualifying pinkies | No dues owed | Passed |
| Zero-dues notices | Notice skipped | Passed |
| One qualifying pinky | $11.30 monthly | Passed |
| Two qualifying pinkies | $22.60 monthly | Passed |
| Individual annual dues | Monthly dues × 12 | Passed |
| Original roster monthly dues | $146.90 | Passed |
| Original roster annual dues | $1,762.80 | Passed |
| Currency formatting | Two decimal places | Passed |
| Dictionary refactoring | Correct dues | Passed |
| Triple-quote compliance | Original convention restored | Passed (source review) |
| PCEP syntax conversion | Temporary quotation exemption | Passed (source review) |
| Earlier regression testing | Output unchanged | Passed |
| Separate dues calculation and presentation (earlier implementation) | Correct individual and collective totals | Passed (manual integration testing) |
| Restored quotation convention | Normal operation, validation and file-error messages unchanged | Passed |
| Read-only CSV write destination | Registration error message | Passed |
| Earlier official roster after quotation restoration | $192.10 monthly / $2,305.20 annually | Passed |
| Six qualifying pinkies | $67.80 monthly / $813.60 annually | Passed |
| Valid registration | Member record created | Passed |
| Non-integer or negative interactive pinky count | Rejected and retried | Passed |
| Empty, whitespace-only, numeric or punctuation-only name | Rejected | Passed |
| Name with letters and digits | Accepted | Passed |
| Name whitespace normalization | Normalized | Passed |
| Duplicate registration names, including case and whitespace variants | Rejected | Passed |
| CSV loading | Existing records loaded | Passed |
| CSV append | Existing records preserved; new row saved | Passed |
| Missing CSV file | Error and termination | Passed |
| Completely empty CSV | Error and termination | Passed |
| Non-integer or negative stored count | Error and termination | Passed |
| Incorrect header | Error and termination | Passed |
| Missing or extra columns | Error and termination | Passed |
| Missing write destination directory | Error; test roster unchanged | Passed |
| Earlier successful CSV registration | 13 members, 27 pinkies; $305.10 monthly / $3,661.20 annually | Passed |
| Stored duplicate name (exact or case variant) | Error and termination | Passed |
| Repeated standalone dues reports (earlier implementation) | Identical totals | Passed |
| Registration function integration | Valid record saved and dues updated | Passed |
| Earlier dues report without registration | $372.90 monthly / $4,474.80 annually | Passed |
| Repeated menu dues report (earlier implementation) | Identical totals | Passed |
| Invalid numeric or alphabetic menu choice | Rejected; menu repeats | Passed |
| Register Cosmo through menu | Row saved; $395.50 monthly / $4,746.00 annually | Passed |
| Earlier independent dues report | Updated totals preserved | Passed |
| Menu exit | Normal termination | Passed |
| Official registration of Scott Lang | 11 members, 19 pinkies; $214.70 monthly / $2,576.40 annually | Passed |
| Reusable CSV loading | Valid records loaded; all seven planned loading error cases produce expected messages | Passed |
| Shared CSV filename configuration | Loading and registration use the selected CSV; records persist after restart | Passed |
| Reorganized administrator menu | All four options work; invalid selection returns to the menu | Passed |
| Separate individual dues report | Payment notices only; exempt members omitted | Passed |
| Official membership statistics | 11 registered, 10 paying, 19 pinkies; $214.70 monthly / $2,576.40 annually | Passed |
| Repeated experimental statistics reports | Identical results without registration | Passed |
| Registration of Wong | Both reports update; 24 registered, 22 paying, 47 pinkies; $531.10 monthly / $6,373.20 annually | Passed |
| Registration of Miss Minutes with zero pinkies | Registered count increases to 25; other statistics unchanged; no payment notice | Passed |
| Experimental registration persistence | Updated statistics and individual dues remain correct after restart | Passed |
| Official roster restored after experimental testing | Both reports match the official roster | Passed |
| Intentional unpacking of unused values in `display_dues()` | Both reports remain correct after replacing unused unpacking targets with `_` | Passed |

Except for official registrations, the CSV and registration
experiments used separate test data.
At the end of this testing cycle, the experimental roster
contained 25 registered members, 22 dues-paying members, and
47 qualifying pinkies, with $531.10 in monthly dues and
$6,373.20 in projected annual dues.
Tony Stark, Scott Lang and Mystique were registered experimentally
in an earlier cycle. Victor Von Doom's earlier registration attempt
triggered the write error handler because the test CSV was read-only.
Victor Von Doom was subsequently registered successfully while
verifying reusable CSV loading. Wade Wilson was registered while
verifying the shared filename configuration. Wong and Miss Minutes
were registered while testing the new reporting functions.
Restart tests confirmed that registration records persisted and
that both reports reflected the saved data.
The experimental roster is separate from the official roster;
Scott Lang has also been registered officially.

The original quotation convention remains in effect. Source review
confirmed that all three apostrophe-containing error messages
retain their original contents. Manual regression tests exercised
startup, dues reporting, registration, persistence, input validation
and all eight planned file-related error paths. Exit codes were
not independently confirmed for every error path.

Docstrings are not currently used by the membership program.

### Planned Testing

| Test | Expected Result |
| --- | --- |
| Header-only CSV | Confirm intended empty-roster policy |
| Existing invalid names or whitespace variants | Define and test validation |
| Multiple registrations in one menu session | Verify each record persists |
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
  ✅ Complete the first permanent member registration (Groot).<br>
  ✅ Clarify registration prompts for administrator-managed registration.<br>
  ✅ Define exceptional membership rules.<br>
  ✅ Establish monthly assessment and annual dues
  projection policies.<br>
  ✅ Rename `calculator.py` to `membership.py` to reflect
  expanded membership management functionality.<br>
  ✅ Extract reusable duplicate detection and validate stored duplicates.<br>
  ✅ Extract reusable dues reporting and registration functions.<br>
  ✅ Implement and manually test the administrator menu.<br>
  ✅ Separate dues calculations from presentation.<br>
  ✅ Complete PCEP certification.<br>
  ✅ Restore the official triple-quote convention.<br>
  ✅ Complete manual regression testing after restoration.<br>
  ✅ Register Scott Lang in the official roster.<br>
  ✅ Extract CSV loading into a reusable function.<br>
  ✅ Centralize membership CSV filename configuration.<br>
  ✅ Implement separate membership statistics calculations and reporting.<br>
  ✅ Reorganize the administrator menu into four options.<br>
  ✅ Display both reports after successful registration.<br>
  ✅ Complete manual functional and regression testing for the new reports.

The membership program loads dictionaries from the configured CSV,
currently `members.csv`, and allows users to view individual dues
and collective statistics without registering a new member. Each successful
registration saves one validated record; the menu allows
additional operations before exit. The repository includes the
official roster, so the program can run from a fresh clone
without requiring the user to create a CSV file.
Publishing local roster changes requires a separate Git commit
and push. Only fictional membership data belongs in the
public CSV.

### Known Limitations

- Stored duplicate full names are rejected case-insensitively,
  but stored names are not normalized or checked for alphabetic characters.
- Registration cannot be canceled to return to the menu.
- Exceptional rules and monthly assessments are not automated.
- Dues calculations currently use floating-point values.
- Full-name comparison does not establish member identity.
- A header-only CSV is accepted; its intended policy is unresolved.
- File read errors other than `FileNotFoundError` may be unhandled.
- Strict CSV parsing and partial-write recovery are not implemented.
- Automated tests, payment tracking, and outstanding balance calculations
  are not implemented.
- Departmental workflows, administrative permissions, and financial
  auditing are not implemented.

## Proposed Development Roadmap

[✔] Completed · [✖] Pending

- [✔] Implement interactive membership registration.
- [✔] Implement initial registration and CSV input validation.
- [✔] Define exceptional membership rules.
- [✖] Implement exceptional membership rules.
- [✖] Implement monthly pinky assessments.
- [✖] Register approved prospective members.
- [✔] Separate duplicate checks, registration and dues reporting
  into reusable functions.
- [✔] Implement an interactive administrator menu.
- [✖] Evaluate monetary precision and representation.
- [✖] Develop automated dues calculation tests.
- [✔] Separate dues calculations from presentation.
- [✔] Restore the original quotation convention after PCEP certification.
- [✔] Extract CSV loading into a reusable function.
- [✔] Centralize membership CSV filename configuration.
- [✔] Separate individual dues reporting from collective statistics.
- [✔] Reorganize and manually test the four-option administrator menu.
- [✖] Gradually separate registration responsibilities.
- [✖] Develop an automated quotation compliance checker.
- [✖] Integrate automated checks into GitHub workflows.
- [✔] Implement persistent membership data storage using CSV.
- [✖] Improve stored-data validation and file recovery.
- [✖] Implement payment tracking.
- [✖] Implement outstanding balance calculations.

CSV is the current storage format.
No final database decision has been made.

Departmental development remains exploratory. Potential Treasury,
records, events, and IT functionality is outlined under Future Union
Administration; it is not a committed implementation sequence.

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
