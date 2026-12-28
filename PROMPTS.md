# PROMPTS.md

## Review Record
- AI assistant: ChatGPT.
- Review type: static analysis of the original legacy implementation.
- Baseline: tests/test_steam_legacy.py as reviewed before its removal from the working tree.
- References: README.md, BasePage, BaseElement, TextBox, Button, Label, and conftest.py.
- This audit does not modify the legacy implementation.
- Recommendations below are a migration plan, not evidence of completed execution.

## Original Audit Prompt
~~~text
Review tests/test_steam_legacy.py without modifying it.
Identify architectural problems, duplicated logic, ineffective assertions,
fragile locators, synchronization problems, price parsing failures,
sorting defects and browser cleanup risks.
Compare the script with the STEAM-TC-001 requirement in README.md.
Propose a migration using the existing BasePage, TextBox, Button and Label
classes, pytest fixtures and parameterized test data.
Keep assertions in tests and preserve the existing scenarios.
~~~

## Additional Constraints
- Preserve both legacy scenarios and add the documented Action / Windows / Co-op scenario.
- Page Objects inherit from BasePage.
- Element wrappers preserve their existing BaseElement inheritance.
- Assertions remain in tests.
- Preserve business coverage while replacing the implementation.

## Requirements Comparison
| Scenario | Search | OS | Player mode | Price order |
| --- | --- | --- | --- | --- |
| Documented STEAM-TC-001 | Action | Windows | Co-op | Ascending |
| Original legacy scenario 1 | strategy | Windows | Single-player | Ascending |
| Original legacy scenario 2 | strategy | macOS | Multi-player | Descending |
- The original ascending scenario does not match the documented search term or player mode.
- Keep all three scenarios as separate parameter sets with distinct report identifiers.
- Extract both title and final price for exactly the first ten results.
- Represent free products as zero and discounted products using their final price.
- Confirm the selected filters and sorting option, not only the final price order.

## Architectural and Duplication Findings
- Each legacy test combines browser setup, navigation, locators, parsing, sorting, and assertions.
- Both tests duplicate browser startup, search actions, filters, extraction, and teardown.
- Existing framework wrappers and BasePage are bypassed by direct Playwright interactions.
- Hardcoded search terms, platforms, player modes, and sort options prevent straightforward reuse.
- The script extracts prices but omits the product titles required by README.md.

## Assertion and Locator Findings
- page.title() is not None accepts empty or unrelated titles.
- A Locator object being non-None does not prove that its DOM element exists.
- The body Locator assertion is duplicated and does not verify application readiness.
- The if search condition checks the Locator object rather than element presence.
- Nested visibility and enabled checks can skip the search flow instead of failing clearly.
- Immediate is_visible checks are snapshots rather than retrying readiness assertions.
- Broad XPath expressions and global text matches risk ambiguous or unrelated matches.
- Filter clicks are not followed by explicit checks that the intended filters are selected.

## Synchronization and Cleanup Findings
- Fixed time.sleep calls cannot establish that dynamic search updates have completed.
- Search, filtering, and sorting can expose stale results while asynchronous updates are pending.
- Browser closure occurs only after the final assertion in each legacy test.
- Earlier failures can bypass browser.close and Playwright shutdown.
- A function-scoped fixture should create a fresh non-persistent context for each parameter set.
- Locale and interface language must be configured explicitly for repeatable text matching.

## Price Parsing and Sorting Findings
- float conversion fails for Free and Free to Play.
- Removing dollar signs and commas assumes a specific price format without validating it.
- Broad exception handling silently drops products when extraction or conversion fails.
- The tests do not require ten extracted prices, allowing incomplete or empty lists to pass.
- Manual bubble-sort bounds allow an out-of-range access through expected[j + 1].
- Sorting exceptions are suppressed instead of exposing the underlying defect.
- Comparing string representations adds unnecessary conversion to a numeric comparison.
- Use Decimal values and sorted with a price key for numeric order validation.
- A commented TC-003 disappears from collection instead of appearing as an explicit skip.

## Phase 2: Architecture Recommendations
- Place SteamHomePage and SteamSearchPage in pages/ and inherit from the existing BasePage.
- Supply BasePage with its required Page, unique BaseElement, and descriptive name.
- Reuse TextBox for search input, Button for actions, and Label for extracted text.
- Add missing input operations to TextBox without changing its BaseElement inheritance.
- Keep navigation, interactions, and extraction in Page Objects; keep assertions in tests.
- Store scenario data externally and represent cases and products with explicit models.
- Parameterize the three scenarios with pytest.mark.parametrize and readable case identifiers.
- Use conftest.py fixtures with yield and protected teardown for context and browser cleanup.
- Align dependent fixture scopes, including set_basic_auth, with the browser fixture scope.
- Reuse existing CLI options and avoid introducing conflicting browser option registrations.

## Refactoring Prompt
~~~text
Refactor the reviewed baseline using the existing framework and the constraints above.
Preserve both legacy scenarios and add Action / Windows / Co-op as a separate case.
Separate Page Objects, models, external data, utilities, fixtures, and test assertions.
Explain changes and list validation commands without claiming unexecuted checks passed.
~~~

## Phase 3: Stabilization Plan
- Replace fixed pauses with auto-waiting actions and observable application-state conditions.
- Register response waits before triggering the action and verify the updated DOM is ready.
- Validate current locators, selected-state markers, and refresh behavior against live Steam.
- Parse Free and Free to Play as Decimal zero; reject unsupported or ambiguous formats.
- Read discount_final_price within each product row instead of combining original and final prices.
- Fail explicitly when extraction fails or fewer than ten usable products are available.
- Replace custom sorting with sorted(key=...) and compare numeric sequences.
- Restore TC-003 as a collected test marked skip with reason STEAM-404: Maintenance.
- Add focused unit coverage for free, regular, grouped, invalid, and ambiguous prices.

## Validation and Status
- Planned checks: compilation, pytest collection, parser unit tests, and repeated Steam E2E runs.
- Record actual commands, outcomes, failures, and environment details after execution.
- Repeated green execution has not been established by this static audit.
- The Phase 4 reflection remains a separate pending deliverable.