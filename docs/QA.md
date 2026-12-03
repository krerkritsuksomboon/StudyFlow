# StudyFlow QA test report

Date: 3 December 2026. Local macOS and Ubuntu EC2 in Stockholm. Automated backend tests use mocked AI responses; live generation was tested separately.

| ID | Test | Expected result | Status |
|---|---|---|---|
| A01 | Automated backend tests | All pass | PASS — 17/17 |
| A02 | JavaScript syntax and local asset requests | No syntax errors; HTTP 200 | PASS |
| M01 | Open app | Workspace renders | PASS |
| M02 | Generate summary | Live summary displayed and saved | PASS |
| M03 | Generate explanation | Explanation produced | PASS (reported) |
| M04 | Generate quiz | Questions produced | PASS (reported) |
| M05 | Generate flashcards | Valid cards produced | PASS after retest (initial failure; direct five-card validation passed) |
| M06 | Document upload, lesson library and export | Features usable | PASS (reported; individual variants not separately recorded) |
| M07 | Updated workspace | UI accepted | PASS (reported) |
| D01 | Terraform plan and apply | Two additions, no changes or deletions | PASS |
| D02 | Cloud-init | Automated setup completes | PASS — done |
| D03 | Gunicorn and Nginx | Both running | PASS |
| D04 | TLS certificate | Trusted IP certificate issued | PASS |
| D05 | HTTPS AI generation | All four tools produce resources | PASS (reported) |
| D06 | Certificate renewal simulation | Renewal succeeds | PASS |

Individual PDF/TXT variants, each export format, all quiz scoring and flashcard review interactions, mobile viewport behavior, every language/level combination, online `/health`, and HTTP redirect verification have not been separately recorded. These remain recommended follow-up checks. No currently reported blocking defect remains.
