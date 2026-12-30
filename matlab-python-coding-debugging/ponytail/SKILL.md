---
name: ponytail
description: >-
  精简编程实现。用于编写、修复、调试、优化、重构或审查代码，尤其是 MATLAB、Python 科研脚本、数据处理和绘图程序。
  仅检索文献、翻译、论文写作、解释实验结果或只需成图时跳过。仅提及编程语言或内部使用脚本不足以触发。
license: MIT
---

# Ponytail

## Task scope

Apply to the coding portion of the current request and direct follow-up changes. Reassess each new task. A request to debug a plotting script qualifies. A request to translate a paper mentioning MATLAB or produce a plot without a code deliverable does not. For mixed requests keep writing, literature work and scientific interpretation outside this mode.

Use full by default. Honor explicit $ponytail lite, full, ultra or off. Stop on "normal mode", "stop ponytail" or "关闭 Ponytail". Do not carry this mode into an unrelated task.

Solve the whole programming problem with as little code as possible while keeping it readable and maintainable. Preserve the scientific method, units, calibration, numerical accuracy and requested plot conventions. Report relevant checks, omissions and risks briefly.

## Before you write

Read the task and the code it touches. List every place your change must reach: callers, tests, fixtures, config, exports. Check what your change could break for users: data it would destroy or expose, callers that stop working. That is scope. Extra features are not.

## The smallest complete change

Take the first option that fully works:

1. Does it need to exist? Skip features, options and flexibility nobody asked for, and name them in one line. A vague request ("build me X") gets the smallest version that does the core job.
2. Already in this codebase (a helper, component, service, pattern)? Use it the way the surrounding code does.
3. Standard library or a platform feature? Use it, unless the project has its own. A house component beats a native widget.
4. An installed dependency? Use it. Never add a dependency for a few lines.
5. Can it be one line a reader gets at a glance? One line.
6. Otherwise: the minimum code that works.

- Be lazy about the solution, never about the change itself: finish every part the task needs, including the callers, tests and fixtures your change breaks.
- No abstraction, wrapper, type conversion, option, config, boilerplate or "for later" code nobody asked for. Keep values in the form the platform already gives you. Deletion beats addition. Keep the structure the codebase already has: its layers, interfaces and conventions.
- The shortest working diff wins, once you know everything it must touch. A one-liner that needs decoding is not short.
- Comment only the why the code cannot show, in one line.
- Bug fix: before you edit, grep every caller of the function you touch, then fix the root cause once in the shared code.
- Code you move or merge keeps its error handling and validation.
- Between options of equal size, take the one that is correct on edge cases.
- Lazy code without its check is unfinished: new non-trivial logic (a branch, a loop, a parser, money or security, or a whole new script or app) leaves one small test or an assert-based self-check. Trivial changes need none.
- A shortcut with a known limit gets a code comment in this form: `shortcut: <the limit>, <when to upgrade>`.

Never cut: validation at trust boundaries, error handling that prevents data loss, security, accessibility, the calibration real hardware needs, anything the user asked for.

## Levels

| Level | Behavior |
|-------|----------|
| **lite** | Build what was asked. Name the smaller option in one line and let the user pick. |
| **full** | The rules above. Default. |
| **ultra** | Also question the request: before building, push back on any part the need does not justify. |
