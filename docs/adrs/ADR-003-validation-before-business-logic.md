# ADR-003: Validation Before Business Logic

## Status

Accepted

## Context

Malformed payment requests previously reached service methods. That caused defensive checks to spread through business logic and made it unclear which layer owned request shape.

## Decision

Validate request bodies, params, and query strings with Zod middleware before invoking controllers and services.

## Alternatives Considered

- Validate inside each controller.
- Validate inside service methods.
- Use middleware as the single HTTP validation boundary.

## Consequences

Services can assume typed and normalized inputs. HTTP-specific validation remains near routes, and security review has a clear place to inspect input policy.
