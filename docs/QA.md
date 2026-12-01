# StudyFlow QA checklist

Record actual results before submission. Automated tests mock the AI API; manual checks require a configured demo.

| ID | Test | Expected result | Status |
|---|---|---|---|
| M01 | Open app | Workspace and lesson library render | Pending |
| M02 | Create, rename, switch, reload, delete lesson | Correct content and results restored; deletion confirmed | Pending |
| M03 | Import UTF-8 TXT, text PDF, invalid file | Text extracted; invalid files rejected | Pending |
| M04 | Generate summary and explanation from notes | Relevant results in selected language | Pending |
| M05 | Generate quiz and submit answers | Correct scoring and explanations | Pending |
| M06 | Generate flashcards; flip and rate | Due dates persist, review mode works | Pending |
| M07 | Generate from topic | AI knowledge mode applies | Pending |
| M08 | Change language, mode, detail and level | Results reflect choices | Pending |
| M09 | Export all tools | Copy, TXT, Markdown and print work | Pending |
| M10 | Theme and mobile viewport | Readable layout and persistent theme | Pending |
| M11 | Wrong code and rate limit | AI requests refused safely | Pending |
| M12 | AWS HTTPS URL and health endpoint | App accessible and /health returns OK | Pending |
