"""Application layer — use-case orchestration.

Organized to grow horizontally, never vertically into a god file:

    application/
        commands/     one file per write-side use case
        queries/      one file per read-side use case
        handlers/     one file per event handler
        services/     shared default implementations of domain ports

A domain port declares WHAT; a service here provides a default HOW using
repositories. Pure logic lives in `domain/<x>/services/`.
"""
