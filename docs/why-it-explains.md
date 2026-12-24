# Why it explains its work

Coding agents are fast, and that speed can cost you the understanding of your own code. Two studies
measured it:

- **Balepur et al., "(Im)Paired Programming: Coding Agents Improve Productivity but Harm Understanding"** ([arXiv 2607.26375](https://arxiv.org/abs/2607.26375)). Coding agents made tasks faster but lowered comprehension, and the ability to extend the code afterwards. People who pasted prompts and accepted edits without looking understood the least.
- **Anthropic, "How AI assistance impacts the formation of coding skills"** ([anthropic.com/research](https://www.anthropic.com/research/AI-assistance-coding-skills)). Developers using AI scored about 17% lower on comprehension. Those who asked questions, wanted explanations, or debugged it themselves with AI as a sounding board kept most of the learning.

So Engineer does the work, and keeps you able to follow it, check it and reverse it:

| Rule | In practice |
|---|---|
| **Explain the change** | Each change comes with what it touched, why, and how it was checked, with real command output |
| **Point at what matters** | It opens the exact lines beside the chat, with a short note |
| **Teach the why** | A sentence or two on anything that isn't obvious, so you can explain the change yourself |
| **Everything can be undone** | Undo a turn, or flip between versions, until you have the one you want |
| **You decide what leaves your machine** | Commits, pushes and GitHub posts wait for you to ask |
