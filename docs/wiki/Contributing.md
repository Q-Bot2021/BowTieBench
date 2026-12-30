# Contributing and verification

```text
Ticket scopes a build
          |
          v
CAD checks geometry and exports
          |
          v
Trial fit checks a real board and print
```

1. Open an [issue](https://github.com/Q-Bot2021/BowTieBench/issues) and
   follow the [agent guide](https://github.com/Q-Bot2021/BowTieBench/blob/main/AGENTS.md) and the
   [ticket procedure](https://github.com/Q-Bot2021/BowTieBench/blob/main/docs/agents/issue-tracker.md).
2. Put shared geometry in `mechanical/lib/bench.py`. Put board geometry in
   the module script.
3. Run `mechanical/tools/export_all`. Every part must report one solid.
4. Run `mechanical/assembly/bench_tray`. It must report 0 interferences
   and 0 blocked key paths.
5. Commit the script, the STL/STP files and `export_report.txt`.

Record separately which board and print you physically checked. Mark a
missing check **Not run**.

[Visual edition](https://q-bot2021.github.io/BowTieBench/wiki/bowtiebench-release-checks.html)
