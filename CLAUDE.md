# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Architecture

`plugin/quickrun.vim` defines extension-based command lists and the `:QuickRun` / `:QuickRunWithType` commands. It prefers Vim's Python 3 interface, falling back to Python 2. `pythonx/quickrun.py` checks for the configured file in the current working directory and passes its contents to `vim.command` as a shell command.

`:QuickRun` prefers the current directory's `.quickrun` file; it does not search parent directories. Otherwise it joins the current filename extension's configured commands with `&&`. `:QuickRunWithType` uses the named type directly. The default C and C++ commands both invoke `g++`; C++ then launches `lldb`. `ReadMe.md` must reflect these actual defaults.

## Checks

There is no build step. Run the offline suite from the repository root:

```sh
python3 -B -m unittest discover -s tests -v
git diff --check
```

The standard-library tests load a fake Vim module before importing the real helper. Temporary working directories cover config lookup, custom names, exact command contents, and error handling. `vim.command` only records calls; no configured command is executed.

`.github/workflows/ci.yml` runs this suite on pushes, pull requests, and manual dispatch with Ubuntu and Python 3.12. It uses read-only repository permissions and installs no test dependencies. This does not check live Vim integration or Python 2.

A runtime check requires Vim compiled with `+python` or `+python3` and the selected command's toolchain. Use a disposable directory and harmless explicit command mapping. Do not run `.quickrun` files, compiler/debugger mappings, or the Git mapping merely to inspect the plugin: they execute real commands. Python helper tests should stub `vim.command`.

Read `.github/CONTRIBUTING.md` before changes: feature work starts with an enhancement issue, and pull requests should explain the change and reproduction.
