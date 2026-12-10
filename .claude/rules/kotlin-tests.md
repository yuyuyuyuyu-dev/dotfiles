---
paths:
  - "**/*.kt"
  - "**/*.kts"
---

## Rules

### Kotlin Tests

Tests written with a Kotlin test framework MUST be split by package, right under the root package: specifications into `spec`, and all other tests into `nonspec`, as in `com.example.spec` and `com.example.nonspec`.
What lies below those two packages MAY be laid out freely.
Code in `nonspec` MAY depend on code in `spec`, but code in `spec` MUST NOT depend on code in `nonspec`.
The arguments of a call to an assertion function, as in `assertEquals(expected = 1, actual = count)`, MUST all be passed by name wherever Kotlin allows it, because which one is the expected value, the actual value, or the message is otherwise hard to tell at a glance.
