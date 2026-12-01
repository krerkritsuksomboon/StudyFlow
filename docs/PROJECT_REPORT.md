# StudyFlow — Project report (working draft)

## Phase 1: Research

The assignment requires a generative AI application hosted on AWS, English documentation, version control on GitHub, and an English screen recording of at least four minutes. StudyFlow addresses the problem of transforming study material into usable learning resources. The planned stack is Python/Flask, HTML/CSS/JavaScript, OpenAI Responses API, pypdf, browser local storage, and AWS EC2 with Terraform.

Prior APL Level 3 materials describe infrastructure provisioning with Terraform, configuration management with user-data, and automated Bash deployment from a Git repository (Iteration 3). The proposed deployment adapts this workflow for a Python application rather than copying the example infrastructure identifiers or credentials.

The main design challenge was limiting scope to a two-to-three-day timeframe. The chosen approach is an adaptive MVP: four core learning tools first, then optional enhancements while prioritizing deployment, testing and documentation.

## Phase 2: Implementation

Initial source files provide a Flask backend, document input, four learning tools, local lesson storage, personalization, access-code checks, rate limits, exports and responsive monochrome interface. Backend tests use mocked responses. Record subsequent implementation decisions and actual results in the development log.

## Phase 3: Finalization

Pending: live AI smoke test, browser QA, AWS Level 3 provisioning, HTTPS verification and end-to-end testing. Record actual deployment URL and test results after completion.

## Phase 4: Problems and solutions

Record observed implementation and deployment problems, root causes, fixes and verification. Do not list hypothetical problems as completed work.

## Conclusion

To be completed after deployment and testing: outcomes, learning, limitations and future improvements.
