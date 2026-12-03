# StudyFlow — Generative AI project report

- **Author:** Krerkrit Suksomboon
- **Date:** 3 December 2026
- **Repository:** https://github.com/krerkritsuksomboon/StudyFlow
- **Live application:** https://16.171.54.19

## Phase 1: Research

The assignment requires a generative AI application hosted on AWS, English documentation, version control on GitHub, and an English screen recording of at least four minutes. I chose StudyFlow to help students transform study material into usable learning resources. I selected Python/Flask for the lightweight backend, HTML/CSS/JavaScript for the interface, OpenAI Responses API for generation, pypdf for text extraction, browser local storage for lessons, and AWS EC2 with Terraform for deployment.

Prior APL Level 3 materials describe infrastructure provisioning with Terraform, configuration management with user-data, and automated Bash deployment from a Git repository (Iteration 3). The proposed deployment adapts this workflow for a Python application rather than copying the example infrastructure identifiers or credentials.

The main design challenge was limiting scope to a two-to-three-day timeframe. The chosen approach is an adaptive MVP: four core learning tools first, then optional enhancements while prioritizing deployment, testing and documentation.

## Phase 2: Implementation

I implemented a Flask backend, document input, four learning tools, local lesson storage, personalization, access-code checks, rate limits, exports and a responsive monochrome interface. The browser sends the study material and preferences to Flask, which validates the request and calls the OpenAI Responses API. The backend validates the JSON output before returning it to the browser. Results are saved in local storage, quiz answers are scored locally, and flashcards support self-assessment and review scheduling. Secrets remain on the server, not in frontend code or Git. I used AI-assisted development to accelerate implementation and reviewed and tested the application.

```mermaid
flowchart LR
  U[Browser] <--> N[Nginx HTTPS]
  N <--> F[Gunicorn / Flask]
  F <--> A[OpenAI Responses API]
  U <--> L[Local storage]
  F --> P[PDF / TXT extraction]
```

## Phase 3: Finalization

Seventeen automated backend tests passed using mocked AI responses. Live generation of summaries, explanations, quizzes and flashcards was confirmed locally. The source code was pushed successfully to GitHub. Terraform created one EC2 t3.micro instance and its security group in Stockholm, with encrypted 12 GB EBS storage. The plan and apply reported two additions and no changes or deletions. The Bash user-data script installed dependencies, cloned the repository and configured Gunicorn and Nginx. Cloud-init reported `done`, and both services were running. I configured server-side secrets and a trusted Let's Encrypt IP certificate with Certbot. All four AI tools worked through the public HTTPS application. The certificate renewal simulation also succeeded. See the [QA report](QA.md) for detailed results and remaining granular checks.

## Phase 4: Problems and solutions

| Problem observed | Solution and verification |
|---|---|
| OpenAI returned HTTP 400 because JSON object mode required an explicit JSON instruction in the input. | Added the JSON instruction and regression test. Live summary generation succeeded and all 17 automated tests passed. |
| Flashcards initially failed in the browser. | A direct five-card request passed validation, and browser retesting succeeded. The original cause was not established. |
| GitHub push returned HTTP 403 under a different cached account. | Used the correct owner's scoped token. Git confirmed that `main` tracked `origin/main`. |
| Certbot 2.9.0 did not support the required IP certificate workflow. | Installed Certbot 5.10.0, used the webroot challenge and issued a certificate. HTTPS generation and simulated renewal succeeded. |

## Conclusion

StudyFlow demonstrates the full workflow from planning to a functional generative AI application hosted on AWS. I gained practical experience in API integration, debugging HTTP errors, validating structured responses, automated testing, Git version control and infrastructure as code. The result is an educational MVP rather than a production service. Future improvements could include OCR, user authentication, synchronized storage, additional browser tests and stronger AI-output evaluation. The dedicated AWS resources should be removed after the assessment when they are no longer required.
