# 浙里办: a WebView that advances before its source does

The Zhejiang Government Service flow showed four useful behaviors: a new visible question can precede the updated XML, hidden nodes can repeat an option label, a busy message can be temporary, and completion has a visible state. None establishes which form, controls or wording today's version uses.

**After each tap**, compare `(form, progress, stem, choices, selection)` with the last observation. Example: screen 4/8 + source 3/8 = no action. Request a new source and a current view. Once both show 4/8, resolve the intended option *in that question's container*. Hidden ancestors, offscreen clones, disabled nodes, duplicate visible matches and overlays disqualify a tap. Never use the first text match, an old element ID or remembered coordinates.

**Bounded reads.** For stale state or `系统繁忙，请联系客服处理！`, wait one second and re-observe, then two seconds and re-observe once more. Share that two-read budget across symptoms for this transition. A changed error string does not reset it. If the expected visible state becomes clear, continue from that state. Otherwise stop. A known read-only refresh can be retried; after an answer, Next or submission, inspect only. Do not dismiss an ambiguous modal, reload a POST or tap again to test delivery.

**Last item.** Progress `8/8`, a final-page label, missing Next, or uncertain remaining steps can mean that choosing an option sends the form. Resolve permission before selecting it. After an authorized attempt, look for a fresh visible completion message or a submitted status for the same form (for example, `已完成` if actually displayed). A hidden “success”, the disappearance of Next, HTTP 200 or a return to the home screen alone is inconclusive.

**Try the synthetic case** from the skill directory:

```sh
python3 scripts/observe.py '服务清楚吗？' '满意' < evals/page.xml
```

`candidate` means one enabled button matched the exact label in the same visible WebView as the expected stem. This offline parser covers native XML for WebViews only. It cannot check recency, question-container bounds, occlusion, truth or permission; check those separately. Use fixture text for CLI arguments, not a person's responses.
