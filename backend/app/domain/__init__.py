"""The pure domain model.

Domains communicate only through their own contracts (`domain/<name>/contracts/`)
and the global envelope in `app.contracts`. A domain NEVER imports another
domain's entities, and NEVER imports infrastructure or the kernel.
"""
