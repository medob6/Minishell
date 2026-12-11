# Minishell

Minishell is a Unix shell written in C for the 42 curriculum by mbousset and salahian. It supports external commands, built-ins, pipelines, input and output redirection, here-documents, and environment expansion.

## Build and try it

Use a Linux environment with a C compiler, Make, and the GNU Readline development headers. On Debian or Ubuntu, the development package is `libreadline-dev`. Python 3 is required for the smoke test.

```sh
make
./minishell
```

At the Minishell prompt, run these examples.

```sh
echo hello | tr a-z A-Z
export MESSAGE=hello
echo "$MESSAGE" > demo.txt
cat < demo.txt
exit
```

The pipeline prints `HELLO`. The last `cat` reads `hello` from `demo.txt`. Run the examples from a disposable working directory if you already have a file with that name.

## How it works

```mermaid
flowchart LR
    Input["Readline input"] --> Lexer["Lexer"]
    Lexer --> Parser["Command and pipeline parser"]
    Parser --> Expand["Word and variable expansion"]
    Expand --> Exec["Execution and redirections"]
    Exec --> Builtins["Built-in commands"]
    Exec --> Processes["External commands and pipes"]
```

The built-ins include `cd`, `echo`, `env`, `exit`, `export`, `pwd`, and `unset`. Readline handles interactive input. The implementation focuses on the 42 exercise subset of shell syntax. Full shell scripting and background job control are outside that scope.

## Test

```sh
make test
```

The smoke test uses a disposable directory and exercises a pipeline, a built-in and expansion, quoting, file redirection, here-documents, and exit status. GitHub Actions runs the test on Linux.
