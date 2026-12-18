# Gaug

**G.A.U.G. — Granular, Application-oriented, Universal, General-purpose Language**

Gaug is a dynamically typed scripting language implemented in C. It pairs a Python-flavored syntax with a batteries-included runtime: files, bytes, hashing, HTTP, imaging, audio, GUI, and native DLL calls all live under one `runtime.*` namespace. Programs run on two interchangeable engines that produce identical results: a tree-walking interpreter and a bytecode VM with fused loop opcodes and a small numeric JIT.

## Quick start

```gaug
# main.gaug
print("Hello World!");
```

```
> gaug main.gaug
Hello World!
```

Statements end with `;`. Comments start with `#`; `## ... ##` is a multiline block comment.

## Highlights

- **First-class types**: numbers, strings with interpolation, lists, dicts, functions, classes, tasks, buffers, and handles. Optional compile-time type annotations with generics, unions, and strict types.
- **Classes**: inheritance with `extends`/`override`, `implements` interfaces, private-by-default members, and `this::*` lifecycle hooks.
- **Modules**: `.gaug` files with `export`, plus an on-demand package system (`gauglib`, `gaugpathlib`) managed by `gaug package`.
- **Async**: `async`/`await` tasks with `task.*` combinators and real OS threads via `threads.*`.
- **Native interop**: `runtime.dll.*` calls into shared libraries, `runtime.cc.*` compiles C at runtime, and a C embedding API (`native/gaug_embed.h`) for hosts.
- **GUI**: windows, widgets, and a canvas under `runtime.gui.*`.
- **Errors**: typed `error`/`assert` with `enum.errors` kinds, `attempt ... except ... finally`, `defer`, and `with` resource blocks.
- **Safe mode**: `--safe` disables file, network, environment, OS, and native-call builtins for running untrusted code.

## Documentation

The full reference lives in this repository:

| Page | Covers |
|---|---|
| [Overview](v1/) | language version and feature summary |
| [Values and types](v1/types/) | every type, literals, annotations |
| [Variables](v1/variables/) | `var`/`let`/`const`, `type new`/`modify`, strict types |
| [Operators](v1/operators/) | arithmetic, string building, indexing, dicts |
| [Control flow](v1/control-flow/) | `if` expressions, `switch`, loops, labels |
| [Functions](v1/functions/) | defaults, named args, variadic, closures |
| [Classes](v1/classes/) | inheritance, hooks, operator overloads |
| [Modules](v1/modules/) | `get`, gauglibs, packages, `embed()` |
| [Errors](v1/errors/) | kinds, `attempt`, `defer`, `with` |
| [Async](v1/async/) | `task.*`, `threads.*`, copy-on-share |
| [Builtins](v1/builtins/) | core functions and `string`/`math`/`list`/`dict`/`gc` |
| [Runtime](v1/runtime/) | `runtime.*` namespaces, safe mode |
| [Native interop](v1/native/) | `dll.*`, `cc.*`, `gui.*` |
| [Packages](v1/packages/) | the seven gauglibs |
| [Command line](v1/command-line/) | flags, `gaug package`, exit codes |
| [Syntax](syntax/) | grammar reference |
| [Embedding](embedding/) | the C embedding API |
