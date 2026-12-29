# unreal-mcp: Agent Control for Unreal, Experimental

[unreal-mcp](https://github.com/chongdashu/unreal-mcp) by chongdashu lets an agent place objects, build simple Blueprints and move the view in Unreal 5.5 or later.

Checked by reading its page on 2026-12-29. Not installed or run for this page.

## Before choosing it

- Its author calls it **experimental and not for production**. The last change was in April 2025.
- The page says MIT, but we found no license file in the repository. Ask the author before shipping or copying its code.
- Its plugin must fit your engine version. Newer Unreal versions may need changes to its code.

So use it for trying things in a **copy** of the project. To place free art in Unreal 5.9, [game-assets-mcp](game-assets-mcp.md) has its own add-on.

## If the user wants to try it

1. Save and commit, then copy the project.
2. Install the plugin and the Python server (3.12 or later) as its page describes, after the user agrees.
3. Test with one cube: create, move, delete.
4. Then one small Blueprint. Compile it and read the messages.
5. Let the agent do blockouts and repeated placing. Complex Blueprint graphs are easier to check when a person builds them or when they are C++.

## Check

- The level opens again without the plugin.
- Blueprints compile without warnings.
- Version control shows only expected files.
