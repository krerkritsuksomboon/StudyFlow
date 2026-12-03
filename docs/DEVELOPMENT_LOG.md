# Development log

## 2026-12-01 — Initial implementation

- Confirmed the course requirements and approved StudyFlow MVP scope.
- Examined Level 3 iterations: Terraform EC2 provisioning, user-data configuration and Bash-based application deployment.
- Implemented the Flask backend, OpenAI Responses API integration, document extraction, input/output validation, and a responsive learning workspace.
- Implemented local lesson storage, quiz scoring, flashcard review scheduling, themes and exports.
- Installed dependencies in a local virtual environment. Ran 16 automated tests with mocked AI responses; all passed. JavaScript syntax check and Bash syntax check passed. Terraform formatting check passed; provider initialization, validation and AWS deployment are pending.
- Live OpenAI generation and browser interaction tests remain pending. The OpenAI API key was not configured in the local environment at the time of the check.

Next: configure the API key privately, test the four tools with a non-confidential sample, complete manual QA and prepare the authorized AWS deployment.

## 2026-12-03 — AI integration and interface refinement

- The initial live AI request returned HTTP 400 because JSON object mode required the word JSON in the input itself. Updated the request and added a regression test.
- The student confirmed successful live summary, explanation and quiz generation. A flashcard request initially failed; a direct five-card request passed validation and the student subsequently confirmed the web feature worked. The cause of the initial flashcard failure was not established.
- Refined the monochrome workspace, responsive layout, study tool tabs and topic-mode feedback. The topic knowledge-mode control now reflects the backend's automatic AI Knowledge selection.
- All 17 automated tests passed; the JavaScript syntax check passed and Flask returned HTTP 200 for the updated page and assets. Visual browser retesting is pending.

Next: verify the refined interface, publish the repository and prepare AWS deployment.

## 2026-12-03 — Cloud deployment and final smoke test

- Published the GitHub repository after resolving an authentication conflict with the correct account and scoped token.
- Configured Terraform for Stockholm, reviewed and applied a plan containing two additions and no changes or deletions.
- Verified cloud-init completion and running Gunicorn and Nginx services.
- Configured server-side environment variables, installed Certbot 5.10.0, issued a short-lived IP certificate and configured Nginx for HTTPS.
- Confirmed online generation for all four tools through the student's tests. Certbot simulated renewal successfully. Both the older package timer and the new snap timer were present.
- Updated report, QA and deployment documentation. Video recording remains pending.
