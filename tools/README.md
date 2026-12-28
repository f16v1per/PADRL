# Tools

Scripts that do a design task, so that people and AI models do not have to repeat the work by hand. A tool lives either in its own folder here or in its own repository. Its `README.md` holds the instructions. Tools in this folder use the [MIT license](LICENSE).

**AI models:** check this table before building geometry yourself. If a tool fits, read its instructions and run it. You do not need to read its source code or load the mesh.

| Tool | Use it to | Related entries |
|---|---|---|
| [Vase Wing](https://github.com/f16v1per/vase-wing) (own repository) | Convert a solid wing or tail panel into one that prints in spiral vase mode, with ribs and spar tubes. A script for Bambu Studio and OrcaSlicer, and an OrcaSlicer plugin. [Step-by-step guide](https://github.com/f16v1per/vase-wing/blob/main/docs/converter-guide.md), [instructions for AI models](https://github.com/f16v1per/vase-wing/blob/main/AGENTS.md) | PROC-WING-001, CONC-WING-001 |

`padrl.py` maintains the library itself. It checks entries and rebuilds `INDEX.md`.

The rules for adding a tool are in [`AGENTS.md`](../AGENTS.md), section 12.
