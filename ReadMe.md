quickrun.vim
---

![GitHub release (latest SemVer including pre-releases)](https://img.shields.io/github/v/release/D0n9x1n/quickrun.vim?include_prereleases)
[![license](https://img.shields.io/github/license/mashape/apistatus.svg?style=flat)](https://mit-license.org/)

Yet, just another quickrun plugin for vim.

### Installation
Take Vundle as an example:

+ Add `Plugin 'MikeCoder/quickrun.vim'` to your vimrc file.
+ Then use `Vundle Install` to install this plugin.


### Config
The defaults in `plugin/quickrun.vim` include these file types:

| Extension | Commands, joined with `&&` |
| --- | --- |
| `cpp` | `!g++ -g "%"` then `lldb ./a.out` |
| `c` | `!g++ -g "%"` then `./a.out` |
| `php` | `!php "%"` |
| `vim` | `source "%"` |
| `py` | `!python "%"` |
| `md` | `MarkdownPreview github` |

C++ opens LLDB after compilation; C also uses `g++`, not `gcc`. The `md` mapping requires a Markdown preview plugin. The plugin also contains a `git` mapping with staging, commit, and push commands; inspect it before use.

Set `g:quickrun_known_file_types` in your **vimrc file** to replace the defaults. For example, this custom mapping runs C with `gcc` and adds Go tests:

```vim
let g:quickrun_known_file_types = {
        \ 'c': ['!gcc "%"', './a.out'],
        \ 'go': ['!go test'],
        \ }
```

`%` represents the current file. Commands run in Vim's current working directory. `go test` is a command for your Go project, not a test suite for this plugin.

### Config with config file
Put a `.quickrun` file in Vim's current working directory to override extension-based defaults for `:QuickRun`. The plugin does not search parent directories. The filename can be changed with `g:quickrun_config_file_name`. Its contents execute as shell commands, so only run configuration you trust.

For example, you can write the following commands in `.quickrun`

```
hexo clean && hexo generate && hexo server
```

Then, run `QuickRun`, you will run the command in your vim.

### Usage
1. Auto detect the filetype.
> + When you editing your file, You can run `:QuickRun` to run your current file.
> + With the built-in defaults, editing *main.c* runs `:!g++ -g "main.c"&&./a.out` when no `.quickrun` file overrides it.

2. Run with spec filetype.
> + When you editing your file, you can run `:QuickRunWithType go` to run your current file.
> + If you are editting *main.md*, the command will be `:!go test` to test the whole go project.

3. You can bind your key with `nnoremap <F5> :QuickRun<cr>` to enjoy the plugin.

### Development

There is no build step or automated test suite. A syntax-only check of the Python helper is:

```sh
python3 -c "import ast, pathlib; ast.parse(pathlib.Path('pythonx/quickrun.py').read_text())"
git diff --check
```

This does not test Vim integration or execute configured commands. See [CLAUDE.md](CLAUDE.md) for the architecture and safe runtime-check boundaries.

### License
See [@LICENSE](./LICENSE)


### TODO
See [@TODO.md](./TODO.md)
