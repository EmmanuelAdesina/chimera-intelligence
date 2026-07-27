# Examples — reference plugin implementations

These packages demonstrate the platform's extensibility contract:
**add a feature by dropping in a package, registering it, and restarting — no
edits to any other layer.**

## `github_collector/`

A reference collector plugin. It implements the global `Collector` port from
`app.contracts.collectors` and ships an entry-point factory (`plugin_factory`)
that the kernel's plugin loader discovers on startup.

### To turn it into a real, installable plugin

1. Move it into its own package/repo.
2. Add to that package's `pyproject.toml`:

   ```toml
   [project.entry-points."chimera.plugins"]
   github_collector = "github_collector:plugin_factory"
   ```

3. `pip install <package>` and restart the platform. The kernel's
   `install_discovered` (see `app/kernel/registry/plugin_loader.py`) finds it,
   calls `plugin_factory(kernel)`, and the collector is registered with the
   collector registry — without touching Opportunity, Search, Workers, API, or
   Platform.

The same pattern applies to notification channels, reasoning engines, or any
new domain: implement the global port, expose an entry-point factory, done.
