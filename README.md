# DevOps Lab Manual

A web version of the DevOps Lab manual for B.Tech CSE (III Year II Semester): 12 experiments covering
Git, GitHub, Jenkins CI/CD, Docker, Kubernetes (Minikube) and Selenium, each with aim, theory,
procedure, complete code, expected output and viva questions.

Prepared by K. Ramesh, Assistant Professor, CSE.

## Repository layout

| Path | Contents |
|------|----------|
| `index.html` | The manual (generated; do not edit by hand) |
| `assets/` | Stylesheet and small script (theme, copy buttons, search) |
| `build.py` | Builds `index.html`; program code is read from `examples/` |
| `examples/` | Runnable programs for every experiment |

| Experiment | Folder |
|-----------|--------|
| 1 Registration form | `examples/exp01-registration-form` |
| 5 Jenkins pipeline | `examples/exp05-jenkins/Jenkinsfile` |
| 7 Flask app + Dockerfile + tests | `examples/exp07-flask-app` |
| 9 Kubernetes manifests + deploy script | `examples/exp09-kubernetes` |
| 10 First Selenium script | `examples/exp10-selenium` |
| 11 JavaScript page + Selenium tests | `examples/exp11-js-testing` |
| 12 Selenium tests for the containerized app | `examples/exp12-selenium-app` |

## Update the page

```bash
python3 build.py      # regenerates index.html
```

Edit the text in `build.py` or the code in `examples/`, run the command, commit and push.
The Vision, Mission, PEOs, POs and PSOs (`STATEMENTS` in `build.py`) are those of Criterion 1 of the NBA site
(department document "AVIH Vision and Mission", B.Tech CSE, and the 11 POs of NBA); change them only together.
Vercel redeploys automatically on every push to `main`.

## Run the sample app

```bash
cd examples/exp07-flask-app
pip install -r requirements-dev.txt && pytest -v
docker build -t techfest-app:1.0 .
docker run -d -p 5000:5000 techfest-app:1.0     # open http://localhost:5000
```
