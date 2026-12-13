## E.1 Video

| Item | Value |
|---|---|
| Title | CPE334 Money Logger — Final demo v1.0.0 |
| Access | https://youtu.be/zsssEskIBEU — YouTube, visibility "Unlisted" (anyone with the link can view) |
| Length | 3:59 |
| Presenters | Sxr1n and Leviathan-c137, presenting together in the same recording |
| Assessed release | `v1.0.0` (`7358faa`, revision `s87ce2df5-00011-dph`) on https://s87ce2df5-4d7hbszvwq-as.a.run.app; the version is shown from `/api/health` in the video |

## E.2 Timestamp index

Segment start times as noted by the students from the uploaded video. The product demonstration follows the order below without separate timestamps for its parts.

| Time | Segment | Content |
|---|---|---|
| 0:00 | Introduction | team, Theme 7, release tag `v1.0.0` and the deployed `/api/health` version `7358faa` |
| 0:20 | Product demonstration | as a user: new cash account with an opening balance (F-07, F-03) → receive salary (F-04) → transfer to the new account (F-09) → payment split over two expense categories (F-05) → Overview, where the opening balance and the transfer are not counted as income or expense (BR-06); persisted result: log out, log in again, History filtered by note text (F-12), favourite (F-13), Reports (F-15, F-16); rule rejection: a payment larger than the account balance is rejected with a message and balances stay unchanged (BR-07) |
| 2:30 | Access restriction | log in again as the administrator: user list (F-02); typing a financial page URL shows "Not allowed." because the server answers 403 (BR-12) |
| 3:30 | Closing | completion summary and known limitations (Part D.5) |
