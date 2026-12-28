# Tools

Scripts that do a design task, so that people and AI models do not have to repeat the work by hand. Each tool has its own folder, and its `README.md` holds the instructions. All tools use the [MIT license](LICENSE).

**AI models:** check this table before building geometry yourself. If a tool fits, read its `README.md` and run it. You do not need to read its source code or load the mesh.

| Tool | Use it to | Related entries |
|---|---|---|
| [`vase-wing/`](vase-wing/README.md) | Convert a solid wing or tail panel into one that prints in spiral vase mode, with ribs and spar tubes. [Step-by-step guide](vase-wing/guide.md) | PROC-WING-001, CONC-WING-001 |

`padrl.py` maintains the library itself. It checks entries and rebuilds `INDEX.md`.

The rules for adding a tool are in [`AGENTS.md`](../AGENTS.md), section 12.
