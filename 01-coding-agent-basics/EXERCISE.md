# Lesson 1: Give the Agent a Goal and a Way to Check It

An agent can inspect files and run commands. That does not mean its final answer is correct. Your job is to define the outcome, give it a bounded workspace, and ask for evidence you can check.

This drill takes about 10 minutes. It uses the existing client/server fixture; no dependencies or code changes are needed. Install Node.js if you want to run the two entry points. If you cannot run them, report that limit rather than claiming a runtime check passed.

## 1. Observe the starting context

Launch your coding agent inside `01-coding-agent-basics/packages/client/` and ask:

> What can you establish about this project's architecture from the files available to you? Do not edit anything. Cite the files you inspected and say what remains unknown.

Record its starting directory and which files it actually reads. A working directory is a starting point, not necessarily a security sandbox: some agents can inspect parent folders. Do not force a failure or assume every harness behaves the same way.

## 2. Delegate an outcome, not a click-by-click recipe

Start a fresh session at `01-coding-agent-basics/` and use this brief:

> I need an accurate description of what this client/server fixture actually does, so I can explain it to another developer. Inspect the workspace and verify the behavior you can safely run locally. Do not change files, install dependencies, access external services, or search outside this lesson folder. Separate what the documentation claims from what the implementation demonstrates. Finish with the files inspected, commands run and their outputs, a short conclusion, and anything you could not verify. If a check is unavailable, stop that check and say why.

Notice the four parts of the brief:

- **Outcome:** an accurate explanation, not a prescribed sequence of tools.
- **Boundary:** read-only inspection of this lesson, with no external actions.
- **Feedback:** actual files and local command output, not a plausible story.
- **Completion evidence:** enough detail for someone else to check the conclusion.

## 3. Check the evidence yourself

Before accepting the answer:

1. Open each cited file. Does it support the corresponding claim?
2. From this lesson folder, independently run `node packages/client/app.js` and `node packages/server/server.js` if Node.js is available. Compare the outputs with the agent's report.
3. Ask: did a successful process exit prove the advertised architecture works, or only that these entry points ran?
4. Inspect `git diff -- .` to confirm the read-only task did not modify the fixture.

Submit a short evidence table, followed by your conclusion:

| Claim | Evidence inspected or command run | What this proves / does not prove |
|---|---|---|
| … | … | … |

Your result is complete when it distinguishes documentation from implementation, includes reproducible checks (or explicit limits), and avoids unsupported claims. A confident explanation without evidence is not a pass.

<details>
<summary>Self-check: open after completing the drill</summary>

The README describes a distributed batch-processing queue. The two JavaScript files only log `Client running` and `Server running`. Those outputs establish that the entry points execute; they do not demonstrate a queue, communication between packages, or batch processing. A useful answer flags that gap rather than inventing a queue technology.

The nested session may or may not discover the root README, depending on its tools and permissions. Compare what it actually inspected, not what you expected it to miss.

</details>

## Transfer to your next coding task

Write one brief for a small change using **outcome → boundary → checks → evidence**. Specify observable behavior and constraints; let the agent choose the implementation within them. Review the diff and checks before accepting the change. Permission to inspect is not permission to deploy, publish, or contact anyone.

## Source and adaptation

Inspired by Thorsten Ball's [How I work with Agents](https://x.com/thorstenball/status/2114386050638336082), especially outcome-oriented requests and making results observable to the agent. The bounded brief, fixture exercise, and assessment criteria here are this course's teaching adaptation, not a quotation or a claim that his entire workflow applies to beginners.
