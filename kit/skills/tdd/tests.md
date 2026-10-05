# Good and Bad Tests

## Good Tests

**Integration-style**: Test through real interfaces, not mocks of internal parts.

```typescript
// GOOD: Tests observable behavior
test("user can checkout with valid cart", async () => {
  const cart = createCart();
  cart.add(product);
  const result = await checkout(cart, paymentMethod);
  expect(result.status).toBe("confirmed");
});
```

Characteristics:

- Tests behavior users/callers care about
- Uses public API only
- Survives internal refactors
- Describes WHAT, not HOW
- One logical assertion per test

## Readable, isolated tests

Make each test's starting conditions, action and expected result clear. Name the behavior and the condition being checked. Shared setup and helpers are fine when they leave that story visible; repeat a small input where it makes the test easier to understand. Several assertions may support one logical outcome; keep unrelated behaviors in separate tests. One concept is not a one-assertion quota.

Give each test the state and resources it needs, and clean up what it changes using the project's test conventions. Use approved isolated resources; apply the receiving project's data-safety and backup/recovery rules before destructive setup or cleanup. Avoid dependence on another test's order or shared mutable state. Control time, randomness and external effects at the agreed boundaries using [mocking.md](mocking.md); isolation does not permit mocking the internal behavior under test.

The following TypeScript snippets illustrate hypothetical public APIs, not runnable project code. For this worked example, the agreed behavior is: completing a task records the injected clock time as an ISO timestamp; creating a task leaves its completion timestamp null. Each factory creates fresh in-memory state. The clock is a system boundary, not the task logic being tested.

```typescript
test("completing a task records its status and completion time", async () => {
  // Arrange: Fresh service and a controlled boundary clock.
  const tasks = makeTaskService({
    now: () => new Date("2026-01-15T10:00:00.000Z"),
  });
  const task = await tasks.createTask({ title: "Inspect roof" });

  // Act: Use the agreed public interface.
  const completed = await tasks.completeTask(task.id);

  // Assert: Two related assertions establish one completion outcome.
  // The literal follows the worked requirement, not a copy of code output.
  expect(completed.status).toBe("completed");
  expect(completed.completedAt).toBe("2026-01-15T10:00:00.000Z");
});

test("a newly created task has no completion time", async () => {
  // This test has its own service; it does not reuse the mutated task above.
  const tasks = makeTaskService({
    now: () => new Date("2026-01-15T10:00:00.000Z"),
  });
  const task = await tasks.createTask({ title: "Inspect roof" });
  expect(task.completedAt).toBeNull();
});
```

Reusing a task mutated by another test can make results depend on execution order. Sharing a service can be safe when each test's state remains independent. A helper that clearly creates fresh state can be useful; the problem is hidden state or obscured intent, not reuse itself. For a bug report about completion time, an assertion showing the wrong timestamp demonstrates the behavior; a missing test dependency before that assertion does not.

## Bad Tests

**Implementation-detail tests**: Coupled to internal structure.

```typescript
// BAD: Tests implementation details
test("checkout calls paymentService.process", async () => {
  const mockPayment = jest.mock(paymentService);
  await checkout(cart, payment);
  expect(mockPayment.process).toHaveBeenCalledWith(cart.total);
});
```

Red flags:

- Mocking internal collaborators
- Testing private methods
- Asserting on call counts/order
- Test breaks when refactoring without behavior change
- Test name describes HOW not WHAT
- Verifying through external means instead of interface

```typescript
// BAD: Bypasses interface to verify
test("createUser saves to database", async () => {
  await createUser({ name: "Alice" });
  const row = await db.query("SELECT * FROM users WHERE name = ?", ["Alice"]);
  expect(row).toBeDefined();
});

// GOOD: Verifies through interface
test("createUser makes user retrievable", async () => {
  const user = await createUser({ name: "Alice" });
  const retrieved = await getUser(user.id);
  expect(retrieved.name).toBe("Alice");
});
```

**Tautological tests**: Expected value restates the implementation, so the test passes by construction.

```typescript
// BAD: Expected value is recomputed the way the code computes it
test("calculateTotal sums line items", () => {
  const items = [{ price: 10 }, { price: 5 }];
  const expected = items.reduce((sum, i) => sum + i.price, 0);
  expect(calculateTotal(items)).toBe(expected);
});

// GOOD: Expected value is an independent, known literal
test("calculateTotal sums line items", () => {
  expect(calculateTotal([{ price: 10 }, { price: 5 }])).toBe(15);
});
```
