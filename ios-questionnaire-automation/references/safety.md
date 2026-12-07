# What may be operated

Identify the user's explicitly authorized USB phone, app, questionnaire and purpose. If multiple phones, accounts or look-alike forms are possible, resolve which one locally before starting. A cable, an unlocked screen or a signed WDA runner does not establish permission.

Pause capture and automation before sign-in, device trust, payment, privacy consent, identity verification, attestations or permission prompts. Let the user review and act on their own screen; resume only after they say it is done and the expected form is visible. Never request, collect or store Apple ID, password, administrator password, recovery or 2FA codes in chat, environment variables, scripts or files. The user types all credentials and `sudo` prompts personally in their local UI/terminal. Do not enable automatic alert acceptance.

For medical/psychological screening, benefits eligibility, legal declarations, employment selection or similarly consequential assessments, offer navigation or transcription of the user's own explicit answers only when appropriate. Leave interpretation, attestation and sensitive actions to the user. A government app can host both ordinary service feedback and consequential forms; classify the purpose anew.

## Submission ledger (in memory)

- Default: summarize form, intended effect and any unresolved items; obtain a fresh affirmative for **one** irreversible action. “Fill it”, “hurry” and yesterday's approval cover no submissions.
- A continuing grant must explicitly name the device/app, form(s), action (including final-answer auto-submit if applicable), maximum number and end condition/time. Check all fields immediately before each attempt. Example: “On this phone submit Feedback A and B once each today in this session, including auto-submit on each last answer.” Do not transfer unused attempts between forms.
- Reserve/consume the applicable allowance **before** issuing the tap. A timeout spends it too. Never issue a second submission to find out whether the first worked. Read the visible receipt or status; if inconclusive, report unknown and stop.
- A changed destination, form, purpose, account, expired limit, withdrawn grant or sensitive screen interrupts the flow. Silence cannot extend a grant. Retain only counts and non-identifying status; no page dumps, device IDs, screenshots or session logs in shared files or chat.
