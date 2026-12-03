# Kistly source screenshots (redesign, main build)

Rendered 3 Dec 2026 from the Kistly app code on `main` (commit 2845f13) with the
render harness: 1080x2340, South African phone (rand, day-first dates), demo data
only. There is no status bar; add a device frame when you compose.

| File | Screen |
|---|---|
| 01-storage-sites | My Storage: site cards with item/location counts and due badges |
| 02-items | Items list: each row shows where the item is |
| 03-item-detail | Item screen: location + Move, warranty countdown, details, history |
| 04-alerts | Alerts grouped Overdue / Soon / Later |
| 05-qr-label | A site's QR label with Print / share |
| 06-first-run-welcome | First run welcome with the sample box |
| 07-first-run-box-label | First run: the new box's own QR label |
| 08-arrival-changes | Arrival screen: "Changed since your last visit" and "Flagged to collect" |

Each comes in `light-` and `dark-`. In-app dates are relative to the render day
(for example "visited 03 Dec"), so crop or blur them if a post must not show a date.
The 06/07 first-run screens ship in the next build (vc10 / iOS 8), not in the
current testing build.
