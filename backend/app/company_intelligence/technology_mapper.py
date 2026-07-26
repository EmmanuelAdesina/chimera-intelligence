<<<<<<< HEAD
"""Technology mapper for target companies."""

from typing import List


class TechnologyMapper:
    """Maps and categorizes technology stacks for security research context."""

    @staticmethod
    def categorize_technologies(techs: List[str]) -> dict[str, List[str]]:
        """Categorize technology stack by tier/domain."""
        categorized = {"languages": [], "frameworks": [], "infrastructure": [], "databases": []}
        lang_set = {"python", "go", "typescript", "javascript", "ruby", "java", "c++", "rust"}
        framework_set = {"react", "vue.js", "spring boot", "django", "fastapi", "rails", "node.js", "graphql"}
        infra_set = {"kubernetes", "docker", "aws", "gcp", "azure", "nginx", "apache"}
        db_set = {"postgresql", "mysql", "redis", "mongodb", "elasticsearch"}

        for t in techs:
            t_lower = t.lower()
            if t_lower in lang_set:
                categorized["languages"].append(t)
            elif t_lower in framework_set:
                categorized["frameworks"].append(t)
            elif t_lower in infra_set:
                categorized["infrastructure"].append(t)
            elif t_lower in db_set:
                categorized["databases"].append(t)
            else:
                categorized["frameworks"].append(t)

        return categorized
=======
"""Maps detected technologies to company profiles.

Not yet implemented — lands in Milestone 3 (Intelligence).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
