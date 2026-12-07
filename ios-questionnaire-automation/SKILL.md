---
name: ios-questionnaire-automation
description: Use when a user authorizes operating a questionnaire on their USB-connected iPhone from macOS, including Xcode/WebDriverAgent setup, Appium XCUITest WebViews, or 浙里办问卷.
---

# USB iPhone questionnaire automation

1. **Scope.** Read [safety boundaries](references/safety.md). Establish the device, app, form, purpose, answer basis and permitted actions before connecting. Stop at sensitive screens. Filling and submitting are separate permissions.
2. **Prepare.** Follow [environment and session](references/environment.md) from host-only diagnosis through USB pairing, signing, tunnel if needed and loopback session startup. Verify the foreground app and form before acting.
3. **Observe → interpret.** Identify the currently displayed stem, progress, full option labels, selected state and navigation. Compare a fresh source with the visible screen. Use [answer strategy](references/answers.md); if facts or meaning are missing, ask instead of guessing.
4. **Resolve → gate → act once.** Scope the locator to the current question. Require one displayed, enabled, unobscured control inside the viewport. Recheck the stem and progress just before the tap. If the tap could submit (including the last answer, Next, or unknown remaining count), stop **before** it unless this exact effect is authorized. Never batch taps.
5. **Observe the transition.** Discard old element handles. Confirm either the intended selection on the same question, an expected next question, or visible completion for this form. A selected radio button is not permission to tap Next. If state is unchanged, stale or busy, use the [bounded recovery procedure](references/zhejiang.md); never replay an uncertain write.
6. **Finish.** Report verified complete, filled but unsubmitted, paused, or outcome unknown, with minimal non-personal evidence. End the session and its support processes even on failure. Use the [offline pressure cards](evals/pressure.md) to rehearse without a device.
