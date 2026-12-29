# MCP for Unity: Let the Agent Work in the Open Editor

[MCP for Unity](https://github.com/CoplayDev/unity-mcp) by CoplayDev connects an agent to a running Unity editor: scenes, objects, scripts, assets, tests, profiler and builds. MIT license.

Checked by reading version 10.4.0's documentation and telemetry code. Not installed or run for this page.

## When to use it

- The user works in Unity and wants scene work done, not only C# files.
- Reading the console, running tests or measuring a scene.

For Godot see [godot-mcp](godot-mcp.md), for Blender [mcp-for-blender](mcp-for-blender.md). Plain script edits need no MCP.

## Two projects with almost the same name

| | MCP for Unity (this page) | [Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) by Ivan Murzak |
|---|---|---|
| License | MIT | Apache 2.0 |
| Unity | 2021.3 or later | 2022.3 or later |
| Works where | On this computer | **Through its cloud by default**, with sign-in. Choose **Custom** for local use without an account |
| Data | Usage events until turned off | The cloud passes tool calls on, and error logs may contain parts of the project |
| Special | Tool groups | Command line for automatic builds, own C# methods as tools, optional use inside the finished game |

Install **one**. For private projects set the second to local before connecting. Its local server starts without a login, so other programs on the computer can call it. Leave its runtime option out of builds for players. Neither was run for this page.

## Set up, only after the user agrees

It needs Unity 2021.3 LTS or later, Python 3.10 or later and [uv](https://docs.astral.sh/uv/).

1. In Unity open the Package Manager, choose **Add package from git URL** and pin a version:
   `https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#v10.4.0`
2. Open **Window > MCP for Unity** and configure only the client in use. **Configure All Detected Clients** changes the settings of every agent it finds.

**Telemetry is on by default.** The code sends usage events with a random ID to the maker's server. To turn it off, set `DISABLE_TELEMETRY=1` in the environment before starting. Tell the user about it either way.

## Work safely

- Commit first. The agent can change scenes, prefabs and project settings.
- Only the `core` tool group is on at the start. Turn on `testing`, `animation`, `ui`, `vfx` or `profiling` when needed and off afterward, so the tool list stays short.
- The `asset_gen` group uses paid services with the user's own keys. Ask before each paid job.
- After changing scripts, wait for compiling to finish and read the console before the next step.
- One agent per editor. Two agents in one scene overwrite each other.
- Do not open the server to the network without its login set up.

## Work loop

1. Read the scene and the console.
2. Make one small change.
3. Compile, read errors, run the tests.
4. Take a picture of the game view and look at it.
5. Save the scene and show the user the changed files.

## Check

- No new console errors or warnings.
- The change is still there after closing and opening the scene.
- Version control shows only the files that should have changed.
