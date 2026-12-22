# LinkedIn

**Twelve commands that run your LinkedIn with you: a daily comment desk that builds relationships through comments, posts off 21 hook formulas in your own voice, replies, your profile scored out of 100, the week's plan, carousels, DMs, your inbox sorted, and a cleanup for any draft. It writes; you post, or with your own Zernio account it posts the comments you approve.** Free and open source, for Claude and ChatGPT. Version 1.6.5.

No sign-up, no install and nothing sent to us.

`/linkedin` is the whole skill, so you don't need to remember the commands. Each command also works on its own, and
the table links each one's own instructions.

<!-- directory:start (written by scripts/sync.py) -->
| What it does | Ask for | Command | Its instructions |
| --- | --- | --- | --- |
| **Run my daily comment desk** | Build relationships through comments (my daily comment desk) | `/linkedin-desk` | [desk](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-desk/SKILL.md) |
| **Write a post** | Write a LinkedIn post from my idea | `/linkedin-post` | [post](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-post/SKILL.md) |
| **Comment on someone's post** | Write a comment on this post | `/linkedin-comment` | [comment](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-comment/SKILL.md) |
| **Reply to my comments** | Reply to the comments on my post | `/linkedin-reply` | [reply](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-reply/SKILL.md) |
| **Score and fix my profile** | Score and fix my LinkedIn profile | `/linkedin-profile` | [profile](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-profile/SKILL.md) |
| **Plan my week** | Plan my week on LinkedIn | `/linkedin-plan` | [plan](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-plan/SKILL.md) |
| **Clean up a draft** | Clean up this draft before it goes out | `/linkedin-cleanup` | [cleanup](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-cleanup/SKILL.md) |
| **Build a document post** | Turn this into a carousel | `/linkedin-carousel` | [carousel](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-carousel/SKILL.md) |
| **Turn one long piece into a week of posts** | Turn my video or newsletter into a week of posts | `/linkedin-repurpose` | [repurpose](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-repurpose/SKILL.md) |
| **Write the invite and the follow-ups** | Write my connection note and follow-ups | `/linkedin-dm` | [dm](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-dm/SKILL.md) |
| **Sort my inbox** | Sort my LinkedIn inbox | `/linkedin-inbox` | [inbox](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-inbox/SKILL.md) |
| **Read what worked** | Tell me what worked in my posts | `/linkedin-audit` | [audit](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/linkedin-audit/SKILL.md) |
<!-- directory:end -->

## Install, update and remove

To start without installing, you can share the link with Claude or ChatGPT: that way is tried in each on the day this
release is published. Install LinkedIn to have `/linkedin` ready in Claude Code, or keep it in the Claude app.

To hear about new versions, choose **Watch**, then **Custom**, then **Releases** at the top of
[the repository](https://github.com/bmacbuilds/linkedin-skill). A star helps other people find it.

<details>
<summary><b>Claude Code plugin</b></summary>

Type these two lines in Claude Code:

```text
/plugin marketplace add bmacbuilds/linkedin-skill
/plugin install linkedin@linkedin-skill
```

Then type `/linkedin`. If another skill already uses that name, type `/linkedin:linkedin` instead.

**Update:** `claude plugin update linkedin@linkedin-skill`. **Remove:**
`claude plugin uninstall linkedin@linkedin-skill`. Nothing you made with it is ever touched.

</details>

<details>
<summary><b>Install script (Mac, Linux, Windows)</b></summary>

**Mac or Linux.** Paste this into Terminal:

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/linkedin-skill/v1.6.5/install.sh | bash
```

**Windows.** Paste this into PowerShell:

```powershell
irm https://raw.githubusercontent.com/bmacbuilds/linkedin-skill/v1.6.5/install.ps1 -OutFile "$env:TEMP\linkedin-install.ps1"; powershell -ExecutionPolicy Bypass -File "$env:TEMP\linkedin-install.ps1"
```

You can read the [Mac and Linux installer](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/install.sh) or the
[Windows installer](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/install.ps1) first. Each adds LinkedIn's own folders to
your Claude Code skills and changes nothing else, and never replaces a skill that is not LinkedIn without asking you.

Then open Claude Code and type `/linkedin`.

**Update** to this version, 1.6.5 (Mac or Linux):

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/linkedin-skill/v1.6.5/install.sh | bash -s -- --update
```

On Windows, add ` -Update` to the end of the Windows install line.

**Another skill already uses `/linkedin`?** Install LinkedIn as `/bmac-linkedin` instead:

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/linkedin-skill/v1.6.5/install.sh | bash -s -- --name bmac-linkedin
```

On Windows, add ` -Name bmac-linkedin` to the end of the Windows install line.

**Remove it.** Nothing you made with it is ever touched.

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/linkedin-skill/v1.6.5/uninstall.sh | bash
```

On Windows, run [uninstall.ps1](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/uninstall.ps1) the same way as the installer.

</details>

<details>
<summary><b>Copy the folders</b></summary>

```bash
git clone https://github.com/bmacbuilds/linkedin-skill.git
mkdir -p ~/.claude/skills && cp -R linkedin-skill/linkedin linkedin-skill/linkedin-* ~/.claude/skills/
```

To use it in one project only, copy the same folders into that project's `.claude/skills/` folder instead.

**Update:** copy them again from the newest release. **Remove:** delete the `linkedin` folders.

</details>

<details>
<summary><b>Keep it in the Claude app</b></summary>

Claude can't save a skill to your account by itself, so you add it once:

1. Download [linkedin.zip](https://github.com/bmacbuilds/linkedin-skill/releases/download/v1.6.5/linkedin.zip).
2. In Claude, open **Customize → Skills → Upload** and choose that file.

On a phone, you can instead start a new chat, paste that link, say "Download this and install it as a skill",
then tap Save. It does not update itself: to update it, do the same with the newest linkedin.zip. To remove it,
delete it in Claude's skill settings.

</details>

<details>
<summary><b>Keep it in ChatGPT</b></summary>

On a ChatGPT Business, Enterprise, Healthcare or Edu plan, ChatGPT takes the same linkedin.zip: open **Plugins**, the
**Skills** tab, then **Add → Upload from your computer**, and choose the file. ChatGPT checks it first; most skills
are ready right away. OpenAI does not offer skill uploads on Free, Plus or Pro yet ([OpenAI's page](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)): there,
paste this page's link into a new chat whenever you want LinkedIn.

</details>

## The rules it follows

- **It posts only what you approve, one way only.** The comment desk posts the day's comments you said yes to,
  through your own Zernio account, and stops at the first warning. Everything else you post and send yourself.
- It never signs in to your account or reads your inbox: you paste what it needs.
- It never automates invites or messages, and never uses a browser or your login to post.
- It never makes up a number, a result or a connection. Where it needs one you have not given, it leaves
  `{{your number}}` and says so.
- It asks before it installs anything, and says what and where.
- It stops only what it started.
- You create every account and key. It never types a password or a card.

## What it runs, sends and fetches

- **Runs:** in Claude Code, your AI runs the skill's small Python 3 helpers, the cleanup and the comment desk
  (`desk.py`), on the computer it works on. It needs nothing installed but Python 3. In a chat app that cannot run code, your AI does the cleanup by hand,
  and says so when you ask it to clean up a draft.
- **Keeps:** your voice profile, weekly plan and log, as small files in `~/.claude/linkedin/` on your computer, or in
  your chat where there are no files.
- **Sends:** nothing to us. LinkedIn has no server, no account, no analytics and no tracking. What you type goes only
  to the AI app you use, as it always does. The comment desk, only if you set it up: the comments you approve go to
  Zernio, under your own Zernio key, to post on your LinkedIn; and, with your own ScrapeCreators key, it asks
  ScrapeCreators for public posts to comment on.
- **Fetches:** when you start it from the link, your AI app opens this repository's files on GitHub. The
  install script downloads the release from GitHub. The cleanup makes no network requests; `desk.py` talks only to Zernio and ScrapeCreators, with your keys, and opens
  each of your offer links once to check it works.

## Free and open source

Built by **[Brian MacDonald](https://github.com/bmacbuilds)**. [MIT license](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/LICENSE) · [Third-party notices](https://github.com/bmacbuilds/linkedin-skill/blob/v1.6.5/NOTICE)

LinkedIn is free. Any usage limits or plan requirements are those of the AI app you use. This project is not
affiliated with Anthropic or OpenAI; Claude and ChatGPT are trademarks of their owners.

## More free skills

The same author's other free skills, each in its own repository, for Claude and ChatGPT unless it says otherwise.

- **[App Cloning](https://github.com/bmacbuilds/app-cloning-skill)**: Turns an idea, an app you like, or screenshots into a working, tested first version.
- **[Builder](https://github.com/bmacbuilds/builder-skill)**: Builds an AI agent for a real business, right in your Claude chat, tested on the business's own example.
- **[Closer](https://github.com/bmacbuilds/closer-skill)**: Runs a small sales team: leads from public listings, cold email drafted for your yes, follow-ups, proposals and the forecast.
- **[Founder](https://github.com/bmacbuilds/founder-skill)**: Tests a business before you launch it: a board, simulated buyers, pricing, a CFO and a business plan with a verdict.
- **[Funder](https://github.com/bmacbuilds/funder-skill)**: Takes a startup from idea to a funded round: market size, the model, the plan and deck, and investors ranked by fit.
- **[Instagram](https://github.com/bmacbuilds/instagram-skill)**: Runs your Instagram with you: reels, captions, carousels, stories, your week, comments and DMs. It writes; you post.
- **[Owner](https://github.com/bmacbuilds/owner-skill)**: Helps run a small business: cash and payroll, bills, invoices, the month-end close, leads, contracts and hiring; nothing sent without your yes.
- **[Reel Editor](https://github.com/bmacbuilds/reel-editor-skill)**: Turns a video of yourself talking into a finished vertical reel, with captions in your own words.
- **[Trader](https://github.com/bmacbuilds/trader-skill)**: Trading research and hypothetical planning in Claude Code, with paper orders only, never live. Not investment advice.
- **[YouTube](https://github.com/bmacbuilds/youtube-skill)**: Runs your channel with you: scripts with a scored hook, the title and thumbnail, an edit list, Shorts and chapters.
