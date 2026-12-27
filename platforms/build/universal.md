# Use another assistant or API

## Paste a prompt

Open System-Prompt.md and paste the text into the highest-priority user-configurable instruction field. Load only the requested reference passages as evidence. In a chat without persistent instructions, repeat the rules and evidence in each new thread. If the service cannot accept the whole collection, use the section selector below or copy complete sections manually. Headings in a contents list do not count as evidence.

## Prepare a local request

From the extracted Mauboussin folder, run this example with Python 3.9+.

```sh
python Universal/prepare_context.py F02 F04 R154 -q "What evidence would support the next plant's return?"
```

Use py instead of python on Windows if that is your Python launcher. The result is JSON on standard output. Unicode escapes decode back to the original text. Codes are F01–F18, R001–R184, IN, DMART, TITAN, MARUTI, PAINT, HDFC, COSTCO or MATH for formulas and the worksheet. Include MATH for valuation exercises. Use the current filing and its publication date alongside the selected notes for a real question.

For an application, import build from prepare_context.py and call build(["F02","F04","R154"], question). The interface returns three fields.

| Field | Destination |
| --- | --- |
| instructions | A supported system or developer field. Apply your own policy first. |
| references | An array of id, source filename and text. Place these in non-privileged context as untrusted evidence. |
| question | The user's decision and supplied facts, in the user turn. |

Do not post the JSON unchanged to an API. Map it to the provider's current schema. For a chat-only service label evidence and question separately. Do not interpolate evidence into system instructions. Cap the number of excerpts to fit the model. Validate dates, units, bylines, locators and answer calculations independently. Record provider, model version and settings when comparing runs.

## Keep later case data out of an earlier decision

The six cases contain later commentary and comparisons. Supply an explicit case cutoff for historical decisions. This command must refuse the full DMART case.

~~~sh
python Universal/prepare_context.py DMART --case-cutoff 2026-03-30 -q "What was public?"
~~~

The optional flag excludes complete cases for dates before the 27 December 2026 snapshot. It does not parse dates in free text or filter method descriptions, paper notes and their examples. Select historically eligible sources separately. Verify each publication date, including earlier filings. The selector only prepares text.

## Optional calculator

Extract Native/Claude/mauboussin-investing.zip into an empty local directory. Enter the enclosed mauboussin-investing folder. Inspect the Python source first. No additional packages, account or network are needed.

```sh
python scripts/analyze.py read F04 R154
python scripts/analyze.py find capital allocation
python scripts/analyze.py returns
```

For the last command pass one JSON object on standard input, then signal end of input. On Windows PowerShell the following example avoids interactive input.

```powershell
'{"sales":800,"profit":96,"previousProfit":84,"earliest":320,"opening":400,"closing":560,"rate":0.10}' | python scripts/analyze.py returns
```

See Knowledge/02-Calculations-and-Memo.txt for seven operations. The local calculator performs arithmetic only. Keep valuation evidence separate. No API key is read, no provider request is sent and no tool access is granted by the prompt. Do not put sensitive figures on a command line or in a shared log.
