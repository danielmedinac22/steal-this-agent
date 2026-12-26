# Steal this agent

Fix your agent with parts from famous ones.

42 parts from Karpathy, Garry Tan, Claire Vo, Cursor, Grok Bot, T3 Code and more. Each one is a small file for Claude Code or Codex.

**[Open the kit](https://steal-this-agent.vercel.app)**

![A robot built from five parts, next to the frames they came from](og.png)

## Install

See the list and choose:

```bash
npx skills add danielmedinac22/steal-this-agent
```

Take one:

```bash
npx skills add danielmedinac22/steal-this-agent --skill proof-audit
```

Read a file before you install it, like any code from the internet.

Four parts need one more step:

- `command-guard` and `keep-every-word` run as hooks. Follow "Turn it on" in their SKILL.md. `keep-every-word` only works in Claude Code.
- `no-flattery` is text for the end of your CLAUDE.md or AGENTS.md. Copy it from [skills/no-flattery/RULES.md](skills/no-flattery/RULES.md).
- `pr-watch` needs the GitHub CLI, signed in.

## The parts

The last column says how we know:

- **published**: we read the code or the exact instructions they put online.
- **described**: there is no public file. We rebuilt it from their posts and interviews.
- **captured**: outsiders extracted the bot’s instructions. The company has not confirmed them.

### Head: “It forgets”

| Part | From | What it does | Source |
|---|---|---|---|
| [`fading-memory`](skills/fading-memory) | Nat Eliason | Old facts fade, nothing gets deleted | [described](https://x.com/nateliason/status/2017636775347331276) |
| [`llm-wiki`](skills/llm-wiki) | Andrej Karpathy | Every source you read becomes a linked page | [published](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) |
| [`keep-every-word`](skills/keep-every-word) | Milla Jovovich | Saves the whole chat before it gets summarized | [published](https://github.com/MemPalace/mempalace) |
| [`lesson-to-check`](skills/lesson-to-check) | Kieran Klaassen and Dan Shipper | A solved bug turns into a test | [published](https://github.com/EveryInc/compound-engineering-plugin/blob/8193a109209056acf3fb2c678fb7da4688f11558/skills/ce-compound/SKILL.md) |
| [`past-mistakes`](skills/past-mistakes) | Alma | Reads its old bugs before it touches the code | [published](https://github.com/yetone/alma/blob/db09ceb846fd0d43b9c68515f74b66707d567e6b/CLAUDE.md) |
| [`memory-index`](skills/memory-index) | Claude Code | A one-page index, with one fact per file | [captured](https://code.claude.com/docs/en/memory) |
| [`skill-patcher`](skills/skill-patcher) | Hermes Agent | Edits its own skills when you correct it | [published](https://github.com/NousResearch/hermes-agent/blob/6a133942eef9ec1ea3e2ceeef19dc043e1083326/agent/background_review.py) |
| [`search-before-answer`](skills/search-before-answer) | Tobi Lütke | Finds your note, then reads all of it | [published](https://github.com/tobi/qmd/blob/efce8a2f0e4a4e0a7de00757e1dd4c786691d779/skills/qmd/SKILL.md) |
| [`live-plan`](skills/live-plan) | Manus | Rewrites its plan after every step | [described](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) |
| [`docs-worth-keeping`](skills/docs-worth-keeping) | T3 Code | Writes down only what the code can’t say | [published](https://github.com/pingdotgg/t3code/blob/f7b9de6b49ffa59d9b9081a008fb291754011bd0/AGENTS.md) |

### Eyes: “Says done too soon”

| Part | From | What it does | Source |
|---|---|---|---|
| [`proof-audit`](skills/proof-audit) | Codex /goal | Nothing is done until there is evidence | [published](https://github.com/openai/codex/blob/2c3aa99b28a441c46d5ccff3deb0e794d7cef93b/codex-rs/ext/goal/templates/goals/continuation.md) |
| [`show-evidence`](skills/show-evidence) | Cursor cloud agents | Hands over screenshots from a real run | [captured](https://github.com/asgeirtj/system_prompts_leaks/blob/cf1f57535147f21b67978bb049f93fea4f7d1632/Cursor/cloud-agents/section-testing.md) |
| [`numbered-spec`](skills/numbered-spec) | Alex Finn | Every requirement has a number to check | [published](https://github.com/finna/Finn-loop/tree/7941b62c946154d15c11b7f24931bb8b6e155f01) |
| [`blind-review`](skills/blind-review) | Addy Osmani | The reviewer never hears your conclusion | [published](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/doubt-driven-development/SKILL.md) |
| [`no-flattery`](skills/no-flattery) | Marc Andreessen | Tells you that you are wrong, first | [published](https://x.com/pmarca/status/2051374498994364529) |
| [`skill-evals`](skills/skill-evals) | Greg Isenberg | Tests a skill overnight and keeps what helps | [described](https://x.com/gregisenberg/status/2128546860163879229) |
| [`ask-the-advisor`](skills/ask-the-advisor) | Perplexity Computer | Asks a stronger model three times | [captured](https://github.com/asgeirtj/system_prompts_leaks/blob/cf1f57535147f21b67978bb049f93fea4f7d1632/Perplexity/perplexity-computer.md) |
| [`interview-first`](skills/interview-first) | Matt Pocock | Interviews you before it builds | [published](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/grilling/SKILL.md) |
| [`every-surface`](skills/every-surface) | T3 Code | Checks every place a change has to reach | [published](https://github.com/pingdotgg/t3code/blob/f7b9de6b49ffa59d9b9081a008fb291754011bd0/AGENTS.md) |

### Body: “I don’t trust it”

| Part | From | What it does | Source |
|---|---|---|---|
| [`command-guard`](skills/command-guard) | Garry Tan | Stops a dangerous command before it runs | [published](https://github.com/garrytan/gstack/blob/bd0197c36601f0ef30b6c57e4274481e6babbb5c/careful/SKILL.md) |
| [`trust-ladder`](skills/trust-ladder) | Claire Vo | Gives access one step at a time | [described](https://www.lennysnewsletter.com/p/openclaw-the-complete-guide-to-building) |
| [`data-tiers`](skills/data-tiers) | Matthew Berman | Knows what it can say, and where | [published](https://gist.github.com/mberman84/885c972f4216747abfb421bfbddb4eba) |
| [`permission-slips`](skills/permission-slips) | Meta Muse | Every permission has a limit and an end date | [captured](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse) |
| [`risk-table`](skills/risk-table) | Codex auto-review | Scores the danger and the permission apart | [published](https://github.com/openai/codex/blob/2c3aa99b28a441c46d5ccff3deb0e794d7cef93b/codex-rs/prompts/templates/guardian/policy_template.md) |
| [`throwaway-lab`](skills/throwaway-lab) | Simon Willison | Experiments far away from your real work | [published](https://github.com/simonw/research/blob/76b42ec15d6e110effda89884964683159d43f8d/AGENTS.md) |
| [`safe-stop`](skills/safe-stop) | T3 Code | Only stops what it started | [published](https://github.com/pingdotgg/t3code/blob/f7b9de6b49ffa59d9b9081a008fb291754011bd0/AGENTS.md) |

### Arms: “I do all the work”

| Part | From | What it does | Source |
|---|---|---|---|
| [`measure-and-keep`](skills/measure-and-keep) | Andrej Karpathy | Runs experiments and keeps the ones that win | [published](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md) |
| [`boss-and-worker`](skills/boss-and-worker) | Peter Steinberger | One model gives orders, another writes the code | [published](https://github.com/steipete/agent-scripts/blob/f96095604b87c0541e02d8652237a6d79481a9a6/skills/codex-first/SKILL.md) |
| [`ship-it`](skills/ship-it) | Boris Cherny | From changed files to a pull request in one word | [published](https://github.com/anthropics/claude-code/blob/12922d7e5f82e34763a16a680690f654dc9ac214/.claude/commands/commit-push-pr.md) |
| [`reply-by-number`](skills/reply-by-number) | Andrew Wilkinson | Answer your email with 1, 2 or 3 | [described](https://every.to/podcast/transcript-opus-4-5-changed-how-andrew-wilkinson-works-and-lives) |
| [`one-queue`](skills/one-queue) | Brian Armstrong | All decisions wait for you in one list | [described](https://x.com/brian_armstrong/status/2119112609223827547) |
| [`act-or-ask`](skills/act-or-ask) | Ryan Carson | Knows what to do alone and what to ask | [published](https://github.com/snarktank/clawchief/tree/1fcd1b61357963c1bc6f396a93ef0bd5f9a9c7c1) |
| [`fresh-worker`](skills/fresh-worker) | Jesse Vincent | A new agent for every task in the plan | [published](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/SKILL.md) |
| [`bug-detective`](skills/bug-detective) | T3 Code | Turns “it’s broken” into a cause and a report | [published](https://github.com/pingdotgg/t3code/blob/f7b9de6b49ffa59d9b9081a008fb291754011bd0/.github/triage/PLAYBOOK.md) |

### Legs: “Stops when I leave”

| Part | From | What it does | Source |
|---|---|---|---|
| [`bug-board`](skills/bug-board) | Pieter Levels | Works through user bugs on a server | [described](https://levels.io/claude-code-server-outran-todo-list) |
| [`study-session`](skills/study-session) | Jason Calacanis | Studies its own job once a week | [described](https://calacanis.substack.com/p/openclaw-and-the-great-hiring-hiatus) |
| [`fresh-loop`](skills/fresh-loop) | Geoffrey Huntley | Starts a new agent for each task, all night | [published](https://ghuntley.com/ralph/) |
| [`quiet-routine`](skills/quiet-routine) | Grok Bot | Stays silent unless something changed | [captured](https://github.com/asgeirtj/system_prompts_leaks/blob/cf1f57535147f21b67978bb049f93fea4f7d1632/xAI/grok-bot/grok-bot.md) |
| [`standing-orders`](skills/standing-orders) | OpenClaw | You give the job once, the schedule repeats it | [published](https://github.com/openclaw/openclaw/blob/6f2b3a16cb2aed54668ba1a1c42583562bfef116/docs/automation/standing-orders.md) |
| [`end-of-day-shift`](skills/end-of-day-shift) | Mitchell Hashimoto | Leaves work running when you log off | [described](https://mitchellh.com/writing/my-ai-adoption-journey) |
| [`read-only-researcher`](skills/read-only-researcher) | OpenAI Dots | Looks for what you missed and touches nothing | [captured](https://github.com/asgeirtj/system_prompts_leaks/blob/cf1f57535147f21b67978bb049f93fea4f7d1632/OpenAI/dots/dreamer.md) |
| [`pr-watch`](skills/pr-watch) | T3 Code | Wakes up when your pull request needs it | [published](https://github.com/pingdotgg/t3code/blob/f7b9de6b49ffa59d9b9081a008fb291754011bd0/apps/server/src/mcp/toolkits/pullRequests/tools.ts) |

Every file is our own version, in our own words. The kit shows what we found in each original, where it falls short and what we changed.

## Tested

We ran the test for each part once in Claude Code, in a clean project, and fixed the ones that failed. The exception is `pr-watch`: we tested its script with simulated pull requests and one real one. In Codex we only ran `proof-audit` and `past-mistakes` from start to finish. The other parts use the same files there, so tell us if one breaks.

## Add a part

Seen someone show their agent? Send the X post to [@dalejo9](https://x.com/dalejo9) or open an issue with the link.

To change the page, edit `page.html`, `parts.py` or `skills/`, then run `python3 build.py`. It writes `index.html`.

## License

MIT for the files in this repo. The originals belong to their authors and keep their own licenses. Logos belong to their owners. The icon files come from [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT).

Not affiliated with or endorsed by anyone listed. Last checked December 26, 2026.
