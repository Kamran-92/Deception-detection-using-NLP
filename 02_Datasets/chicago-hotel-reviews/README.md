# Chicago Hotel Reviews = Deceptive Opinion Spam Corpus
- Source: ACL Anthology attachment https://aclanthology.org/attachments/P11-1032.Datasets.zip ; Ott et al. ACL 2011 (positive) + Ott et al. NAACL 2013 (negative). Original site myleott.com/op_spam and /op-spam.html returned 404 on 2026-12-24.
- Downloaded: P11-1032.Datasets.zip (818,564 bytes, sha256 dacd5e06f01029f5904f6445f659bde9ea0de51c15715735e3816301b7a5fb19). NOTE: despite .zip name it is gzip/tar (op_spam_v3/, 2,014 entries, TripAdvisor truthful + MTurk deceptive, .uni/.bi.txt) — use `tar tzf`.
- Content/limitation: ACL attachment is the 2011 positive subset (400 truthful + 400 deceptive, 20 Chicago hotels). Full v1.4 adds 800 negative reviews (1,600 total) and was not obtainable from the dead original site.
- License: CC BY-NC-SA 3.0 Unported (per corpus README).
- Duplicate note: 'Opinion Spam Dataset' in this batch is this same corpus — see ../opinion-spam-dataset/README.md, not re-downloaded.
