"""Infrastructure — boring, technology-only adapters.

This layer knows about technology (SQLAlchemy, Redis, Neo4j, OpenSearch, Celery,
event buses) and NOTHING about bug bounty programs. It implements the ports
declared by the domain/application layers. If an infrastructure module starts
knowing about business rules, the architecture is broken.
"""
