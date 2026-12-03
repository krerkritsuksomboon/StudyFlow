# StudyFlow — English video presentation

Target duration: 5–6 minutes. Record the screen and speak naturally. Show real results; never show API keys, access codes, private keys, account details or `.env` files.

## 0:00–0:45 — Introduction (live HTTPS workspace)

Hi, my name is Krerkrit Suksomboon. Today I am going to present my generative AI project called StudyFlow. It is a web application designed to help students organize study materials and learn more efficiently. Instead of reading a long document and manually creating study notes, users can generate summaries, explanations, quizzes and flashcards with the help of AI. The application is hosted on AWS and can be accessed through a public HTTPS URL.

## 0:45–1:35 — Research and planning (report and README)

During the research phase, I read the project requirements and reviewed the Level 3 deployment material from my APL. I wanted to build something useful within the time available, so I focused on four core AI features. I chose Python and Flask for the backend because it is a lightweight framework. For the frontend I used HTML, CSS and JavaScript. I selected the OpenAI Responses API for generative AI and local storage to save lessons in the browser. For the infrastructure, I chose AWS EC2 and Terraform based on the Level 3 approach we had previously worked with.

## 1:35–2:30 — Implementation (architecture and source code)

The application consists of a frontend and backend. When the user enters a topic or uploads a text-based PDF or TXT document, the browser provides the study material. The user can customize the language, level, detail and knowledge source. When Generate is pressed, the frontend sends a request to Flask. The backend checks the access code and validates the input, then sends a request to OpenAI. OpenAI returns structured JSON. The backend validates the response and sends it back to the frontend, which displays and saves the result. The API key is stored on the server and is not included in the frontend or Git repository. This is important because the API is a paid service. I also implemented rate limits and file size limits.

## 2:30–3:35 — Demo (live application)

Here is the live application. I can create a new lesson and enter a topic, for example Python variables and data types. I select English, beginner level and balanced detail. The summary tool creates an overview of the topic. The explanation tool provides more detail, while the quiz tool generates questions with answer choices and explanations. The flashcard tool lets me review concepts, flip a card and mark whether I know the answer. Lessons are stored in the browser, so I can return to them later on the same device. The interface also supports multiple languages, appearance settings and exporting learning material. I will demonstrate a few of these features now.

## 3:35–4:35 — AWS and testing (GitHub and terminal evidence)

After testing locally, I pushed the code to GitHub. I used Terraform to create an EC2 instance and a dedicated security group in the Stockholm region. The Terraform plan showed two resources to add and no changes or deletions. I used user-data to install the dependencies, clone the repository and configure Gunicorn and Nginx automatically. This follows the Level 3 deployment workflow. I checked that cloud-init completed and that both services were running. I then configured HTTPS with a Let's Encrypt certificate and checked simulated certificate renewal. The four AI features were tested on the live application. In addition, the automated backend tests passed seventeen out of seventeen tests.

## 4:35–5:30 — Problems and conclusion (report and working app)

One problem I encountered was an HTTP 400 response from OpenAI. The API required the word JSON in the input when using JSON object mode. After checking the error details, the request was corrected and an automated regression test was added. Another issue was a GitHub access error caused by the wrong cached account. Using the correct account and a scoped token resolved the push. I also needed a newer version of Certbot to obtain a certificate for the public IP address. This project helped me understand how frontend, backend, AI APIs, version control and cloud infrastructure work together. StudyFlow is now a functional educational MVP, and in the future I could add OCR, accounts and synchronized learning progress. Thank you for watching.
