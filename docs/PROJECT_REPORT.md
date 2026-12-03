# StudyFlow — Generative AI Project Report

- **Author:** Krerkrit Suksomboon
- **Date:** 3 December 2026
- **Repository:** https://github.com/krerkritsuksomboon/StudyFlow
- **Live application:** https://16.171.54.19

## Phase 1 — Research (pre-study)

### Purpose and information gathering

The assignment requires a generative AI application hosted on AWS, English documentation, version control on GitHub, and an English screen recording of at least four minutes. I chose StudyFlow to help students transform study material into usable learning resources. Students can enter a topic, paste text or upload a document and generate summaries, explanations, quizzes and flashcards tailored to their learning preferences.

I reviewed the assignment instructions and the Level 3 APL course material. The deployment approach is based on Level 3 Iteration 3: Terraform provisions infrastructure, and a user-data script configures the operating system and deploys application code from Git. I adapted that approach to a Python web application. During implementation, I used practical tests and error messages to validate the AI integration and hosting approach. The technical references at the end of this report support the technologies and methods used.

### Technology selection

| Technology | Purpose and reason for selection |
|---|---|
| Python and Flask | Lightweight backend for routing, validation and API integration, suitable for a small web application. |
| HTML, CSS and JavaScript | Responsive interface without the complexity of an additional frontend framework. |
| OpenAI Responses API | Generates the four core learning resources without training a model. |
| pypdf | Extracts text from text-based PDF documents. |
| Browser localStorage | Saves lessons and preferences without requiring a database or user accounts. |
| Pytest | Runs automated backend checks without consuming AI API credit. |
| AWS EC2, Terraform and Bash user-data | Provides reproducible infrastructure and automated initial deployment, following Level 3. |
| Gunicorn and Nginx | Runs the Flask application as a service and serves it through a reverse proxy. |
| Git and GitHub | Tracks source changes and makes the project available for deployment and assessment. |

### Work plan

The work was organized into a short, priority-based development plan:

1. Define the study problem, scope and technology stack.
2. Set up the Python environment, Git repository and basic web application.
3. Implement AI integration, document input, learning tools and local persistence.
4. Test the application locally, resolve defects and refine the interface.
5. Publish the code to GitHub and deploy the infrastructure with Terraform and user-data.
6. Configure HTTPS, verify the live features, document the results and prepare the presentation.

### Research problems and solutions

The main planning challenge was completing a working application within two to three days. I considered a broader learning workspace but reduced the immediate scope to the four core AI tools and essential supporting features. I kept accounts, synchronized storage and study planning outside the initial release. This made the project realistic while still fulfilling the GenAI and AWS requirements.

The deployment instructions referred to Level 3 without specifying a framework or hosting configuration for this application. I used the previous APL Level 3 iterations to clarify the intended infrastructure and automation approach. I then planned a single EC2 instance and automated initial deployment instead of a more complex infrastructure or CI/CD pipeline.

## Phase 2 — Implementation

### Development sequence

The first implementation established the project structure, the Flask backend and the browser interface. I then implemented the document and topic inputs, the OpenAI request and response-handling logic, and the four learning tools. The subsequent interface refinement improved the monochrome layout and topic-mode feedback. Git commits were used to preserve these stages.

| Component | Responsibility |
|---|---|
| `app.py` | Flask routes, PDF/TXT extraction, input validation, access-code checks, rate limits and AI response handling. |
| `templates/index.html` | Learning workspace layout and input controls. |
| `static/app.js` | Lesson management, AI requests, rendering, quiz scoring, flashcard review and exports. |
| `static/style.css` and `static/workspace.css` | Responsive, monochrome presentation, including light and dark modes. |
| `tests/test_app.py` | Automated backend and regression tests. |
| `infra/` | Terraform infrastructure configuration and Bash user-data template. |
| `docs/` | Technical documentation, QA results, development log and presentation script. |

### Application workflow and architecture

The browser sends the study material and preferences to Flask, which validates the request and calls the OpenAI Responses API. The backend validates the JSON output before returning it to the browser. Results are saved in local storage, quiz answers are scored locally, and flashcards support self-assessment and review scheduling.

```mermaid
flowchart LR
  U[Browser] <--> N[Nginx HTTPS]
  N <--> F[Gunicorn / Flask]
  F <--> A[OpenAI Responses API]
  U <--> L[Local storage]
  F --> P[PDF / TXT extraction]
```

The API key is stored on the server, not in frontend code or Git. A demo access code is required before AI generation, and rate limits and document size limits help control API usage. Uploaded content should not contain confidential information.

### Implementation problems and solutions

The first live AI request returned HTTP 400. Direct testing revealed that OpenAI required an explicit JSON instruction in the input when using JSON object mode. The request was corrected, and a regression test was added. Summary generation then succeeded. Flashcards also failed initially in the browser; a direct five-card request passed validation, and browser retesting succeeded. The original cause of the flashcard failure was not established.

I used AI-assisted development to accelerate implementation and reviewed and tested the resulting application. I used Git to track changes and maintained the documentation alongside development.

## Phase 3 — Finalization and improvement

### Testing and improvements

Seventeen automated backend tests passed using mocked AI responses. Live generation of summaries, explanations, quizzes and flashcards was confirmed locally. The interface was refined to improve navigation, visual consistency, responsive layout and topic-mode feedback. Reusing saved resources and limiting request and document size were included to help control API usage. Individual browser and device combinations were not tested exhaustively; the [QA report](QA.md) records the verified results and remaining granular checks.

### AWS deployment and publication

The source code was pushed successfully to GitHub. Terraform created one EC2 `t3.micro` instance and its security group in the Stockholm region (`eu-north-1`), with encrypted 12 GB EBS storage. Both the plan and the apply reported two additions and no changes or deletions. The Bash user-data script installed dependencies, cloned the repository and configured Gunicorn and Nginx. Cloud-init reported `done`, and both services were running.

I configured server-side secrets and a trusted Let's Encrypt IP certificate with Certbot. All four AI tools worked through the public HTTPS application. The certificate renewal simulation also succeeded. The [deployment guide](DEPLOYMENT.md) describes the configuration and verification steps.

### Finalization problems and solutions

An initial GitHub push failed with HTTP 403 because Git used a different cached account. Using the correct account and a repository-scoped token allowed the push to succeed. The preinstalled Certbot version was too old for the selected IP certificate workflow. Installing a supported version, configuring the webroot challenge and updating Nginx allowed HTTPS to work. A simulated renewal verified the certificate renewal process.

## Phase 4 — Problems and solutions (summary)

| Problem observed | Solution and verification |
|---|---|
| Broad scope and limited development time. | Prioritized a focused MVP and postponed optional features. |
| The course required Level 3 without prescribing an application stack. | Reviewed previous APL deployment materials and adapted Terraform plus Bash user-data to Flask. |
| OpenAI returned HTTP 400 because JSON object mode required an explicit JSON instruction in the input. | Added the JSON instruction and regression test. Live summary generation succeeded and all 17 automated tests passed. |
| Flashcards initially failed in the browser. | A direct five-card request passed validation, and browser retesting succeeded. The original cause was not established. |
| GitHub push returned HTTP 403 under a different cached account. | Used the correct owner's scoped token. Git confirmed that `main` tracked `origin/main`. |
| Certbot 2.9.0 did not support the required IP certificate workflow. | Installed Certbot 5.10.0, used the webroot challenge and issued a certificate. HTTPS generation and simulated renewal succeeded. |

## Technical references

Course materials consulted for the project:

- JENSEN / APL, *Instruktioner GenAI arbete* — assignment requirements.
- JENSEN / APL, *Dokumentation, videoinspelning och Github* — documentation, video and publication requirements.
- APL Level 3 Iteration 1–3 materials — infrastructure provisioning, user-data configuration and Bash-based deployment.

Official technical references checked for this consolidated report:

- [Flask Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/) — Flask application structure and routing.
- [OpenAI API platform documentation](https://platform.openai.com/docs/) — model integration and structured generation.
- [AWS EC2 user data documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html) — running configuration scripts at instance launch.
- [HashiCorp Terraform: Create infrastructure](https://developer.hashicorp.com/terraform/tutorials/aws-get-started/aws-create) — provisioning EC2 using Terraform.
- [Let's Encrypt: Six-Day and IP Address Certificates in Certbot](https://letsencrypt.org/2026/03/11/shorter-certs-certbot/) — IP certificate issuance using Certbot.

## Conclusion

StudyFlow demonstrates the full workflow from planning to a functional generative AI application hosted on AWS. I gained practical experience in API integration, debugging HTTP errors, validating structured responses, automated testing, Git version control and infrastructure as code. The result is an educational MVP rather than a production service. Future improvements could include OCR, user authentication, synchronized storage, additional browser tests and stronger AI-output evaluation. The dedicated AWS resources should be removed after the assessment when they are no longer required.
