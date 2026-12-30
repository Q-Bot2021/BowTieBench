# Issue tracker

Use [Q-Bot2021/BowTieBench issues](https://github.com/Q-Bot2021/BowTieBench/issues).
Canonical triage labels are `needs-triage`, `needs-info`, `ready-for-agent`,
`ready-for-human` and `wontfix`.

1. Read the issue, comments, parent, blockers, and owning plan. Match the
   checkout remote to the tracker before writing.
2. Use `tickets/{system}/{category}/ticket_NN`, or add a subsystem segment
   when it owns the work. Use categories `SE`, `Design`, or
   `Implementation`, and pad the ticket number to at least two digits.
3. Keep one breadcrumb in `docs/tickets/ticketNN.md` with the plan,
   relationships, branch, acceptance progress, and validation evidence.
   Use native GitHub parent and blocker links and verify them by reading
   them back.
4. Update checklist items only from published evidence. Use `Refs #NN` in
   commits and pull requests while acceptance remains open.
5. After maintainer acceptance, merge to `main`, post and verify a
   resolution comment, record its URL in the breadcrumb, then close the
   issue once local and remote records agree.
