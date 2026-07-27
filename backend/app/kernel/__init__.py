"""The kernel — stateless platform orchestration.

The kernel owns ONLY orchestration concerns:
  * module registry + plugin loading
  * application lifecycle (startup/shutdown)
  * dependency injection (composition root)
  * command/query/event dispatch
  * capability discovery (read-optimized cache)

It holds NO persisted business state. Capability activation state, for example,
is owned by the `capabilities` domain; the kernel merely caches a read-only
snapshot through the `CapabilityProvider` interface so runtime checks are O(1)
with no database calls and no dependency from kernel -> business domain.
"""

from app.kernel.container import Container

__all__ = ["Container"]
