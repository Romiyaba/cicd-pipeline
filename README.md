# CI/CD Practice Project

Run locally:
    pip install -r requirements-dev.txt
    pytest
    python app.py            # http://localhost:5000

Docker:
    docker build -t cicd-practice .
    docker run -p 5000:5000 cicd-practice

Endpoints: /  /health  /add?a=2&b=3

Pipelines included: GitHub Actions, GitLab CI, Jenkins.

Practice ideas:
 1. Break a test on purpose and watch the pipeline fail.
 2. Add a Trivy image scan stage.
 3. Add a deploy stage (SSH to a VM, or Kubernetes / Render / AWS).
 4. Add branch rules: deploy only from main.
