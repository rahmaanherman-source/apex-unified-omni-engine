# APEX product report — accessibility, simplicity and fair pricing

**Status** · Product direction for APEX Studio, Gabby, Omnis and future APEX applications. Implementation and measurement are pending.

## The customer problem

A listener has finished reviewing a take. The player has open space, yet deleting the take requires a search through menus. The listener leaves unwanted files behind. Later, finding the right recording takes longer.

Use what the customer already selected. Keep everyday actions visible, make mistakes easy to reverse and show the full cost before anyone commits. The aim is to earn repeat business by saving customers time and charging a fair price.

## First application — the active player

Display the current filename and duration above the transport. Place **Play/Pause**, **Download**, **Rename** and **Delete** directly on the player. Keep Delete separate from playback controls to prevent accidental taps. On a narrow screen, wrap actions onto a second row. Collapse advanced controls first.

When the listener taps Delete, open one compact confirmation.

> **Delete current file?**
>
> Conversation Audio.mp3 · 3:35 · MP3
>
> Move this recording to Trash? You can restore it later.
>
> **Delete This File**　 **Choose Another File**　 **Cancel**

- Default to the open file. Bind the confirmation to its unique ID. If playback advances or the file changes, stop and show the updated target before deleting anything.
- Choose Another File opens the library with the current file selected. Show the new name and location before confirming. Distinguish duplicate names by folder or version.
- With no active file, offer Choose a File. Never guess the last item. Distinguish removing a queue entry from deleting a stored file.
- Move only the confirmed file to Trash. After success, announce “Conversation Audio.mp3 moved to Trash” and offer **Undo** immediately. Keep Restore available in Trash after the notice disappears. Never promise recovery on storage that cannot provide it.
- Cancel and Escape leave playback and files unchanged. If deletion fails, keep the file listed and explain how to retry. Avoid duplicate requests on repeated taps.

## Accessibility checks for every application

- Use visible labels, recognizable icons and descriptive accessible names. Support touch, keyboard and screen readers. Keep focus visible and follow the visual order.
- Give controls room for comfortable taps. Test at 320 CSS pixels wide and 200% zoom. Check contrast and communicate state without relying on color alone.
- Start confirmation focus on Cancel. Keep focus inside the open dialog. Return focus to a useful control on close and announce results without interrupting the task.
- Test deleting the active item, choosing another, cancellation, duplicate names, playback changes, lost connections, Undo and Restore. Repeat with keyboard alone and a screen reader.

## Fair pricing

Show the total price, included work, exclusions and delivery format before confirmation. For credits, show the exact cost, available balance and remaining balance. Explain any additional charges for exports, revisions or repeat processing. Offer a lower-cost option when it meets the same need. Reuse completed work where possible and prevent duplicate charges on retries.

## How to tell whether it works

Record a baseline before rollout. Compare the same tasks and customer groups after release. Report sample sizes, dates, device type and observed results. Keep filenames, recordings and customer content out of analytics.

| Question | Measure |
| --- | --- |
| Can people find Delete? | First-attempt success without help, median time and taps from an open file to confirmation |
| Can people finish safely? | Successful deletions per attempt, wrong-file reports, Undo and Restore success |
| Is the price understood? | Customers who can state the total before checkout, unexpected-charge reports per 100 orders |
| Do customers come back? | Share of first-time buyers who purchase again within 30 days, using cohorts with a full 30 days of follow-up |

Treat repeat purchases as a hypothesis to test. A faster flow is a poor trade if it increases wrong-file deletions or makes recovery harder.
