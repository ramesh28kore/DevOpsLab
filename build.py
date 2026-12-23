"""Build index.html for the DevOps Lab Manual.

Program code shown on the page is read from the examples/ folder, so the page and the
runnable files never drift apart.  Run:  python3 build.py
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
EX = ROOT / "examples"


# ---------------------------------------------------------------- helpers
def code(text, label=None):
    """A code block with an optional file/terminal label."""
    lab = f'<span class="label">{escape(label)}</span>' if label else ""
    return f'<div class="code">{lab}<pre><code>{escape(text.strip(chr(10)))}</code></pre></div>'


def out(text, label="Output"):
    return (f'<div class="code"><span class="label out-label">{escape(label)}</span>'
            f'<pre class="out">{escape(text.strip(chr(10)))}</pre></div>')


def src(rel, label=None):
    return code((EX / rel).read_text(), label or rel.split("/")[-1])


def viva(pairs):
    return "".join(f'<details class="viva"><summary>{q}</summary><div>{a}</div></details>' for q, a in pairs)


def steps(items):
    return '<ol class="steps">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


# ---------------------------------------------------------------- Criterion 1 statements
# Vision, Mission, PEOs and PSOs of the institute and of the B.Tech CSE programme, as in the department
# document "AVIH Vision and Mission" (17-12-2026, unchanged on 23-12-2026), and the 11 POs of NBA (GAPC V4.0).
# Keep this the same as Criterion 1 of the NBA site.
STATEMENTS = {
 "institute_vision": "To develop highly competent, innovative, and socially responsible professionals with ethical values and a commitment to excellence.",
 "institute_mission": [
  "To impart quality technical education through effective teaching–learning practices, outcome-based education, and experiential learning.",
  "To enhance students' technical competencies, critical thinking, problem-solving, research, and innovation skills through industry-oriented and interdisciplinary learning.",
  "To promote professional ethics, human values, leadership qualities, entrepreneurship, and social responsibility among students.",
  "To foster a culture of research, innovation, lifelong learning, and industry–institute collaboration for sustainable development and societal advancement."
 ],
 "dept_vision": "To develop highly competent, innovative, industry-ready, and research-oriented computing professionals with strong ethical values, leadership qualities, and a commitment to technological excellence and societal advancement.",
 "dept_mission": [
  "To impart quality education in Computer Science and Engineering through an outcome-based curriculum, effective teaching–learning practices, and emerging technologies to develop highly competent professionals.",
  "To enhance students' technical skills, computational thinking, problem-solving abilities, and industry-oriented competencies to prepare them for evolving technological challenges and professional careers.",
  "To promote research, innovation, creativity, and interdisciplinary learning through advanced projects, industry collaboration, and continuous engagement with emerging technologies.",
  "To promote professional ethics, human values, leadership qualities, and social responsibility while fostering lifelong learning and technological excellence for societal advancement."
 ],
 "peos": [
  [
   "PEO1",
   "Technical Competency",
   "Graduates will establish successful professional careers by applying fundamental and advanced knowledge of Computer Science and Engineering, emerging technologies, and problem-solving skills."
  ],
  [
   "PEO2",
   "Industry Readiness",
   "Graduates will demonstrate professional competence, adaptability, teamwork, and effective communication to meet evolving industry requirements and technological challenges."
  ],
  [
   "PEO3",
   "Research and Innovation",
   "Graduates will pursue research, innovation, entrepreneurship, and lifelong learning to develop creative and sustainable solutions to real-world problems."
  ],
  [
   "PEO4",
   "Ethics and Leadership",
   "Graduates will demonstrate professional ethics, human values, leadership qualities, and social responsibility while contributing to technological excellence and societal development."
  ]
 ],
 "pos": [
  [
   "PO1",
   "Engineering Knowledge",
   "Apply knowledge of mathematics, natural science, computing, engineering fundamentals and an engineering specialization as specified in WK1 to WK4 respectively to develop to the solution of complex engineering problems."
  ],
  [
   "PO2",
   "Problem Analysis",
   "Identify, formulate, review research literature and analyze complex engineering problems reaching substantiated conclusions with consideration for sustainable development. (WK1 to WK4)"
  ],
  [
   "PO3",
   "Design/Development of Solutions",
   "Design creative solutions for complex engineering problems and design/develop systems/components/processes to meet identified needs with consideration for the public health and safety, whole-life cost, net zero carbon, culture, society and environment as required. (WK5)"
  ],
  [
   "PO4",
   "Conduct Investigations of Complex Problems",
   "Conduct investigations of complex engineering problems using research-based knowledge including design of experiments, modelling, analysis & interpretation of data to provide valid conclusions. (WK8)."
  ],
  [
   "PO5",
   "Engineering Tool Usage",
   "Create, select and apply appropriate techniques, resources and modern engineering & IT tools, including prediction and modelling recognizing their limitations to solve complex engineering problems. (WK2 and WK6)."
  ],
  [
   "PO6",
   "The Engineer and The World",
   "Analyze and evaluate societal and environmental aspects while solving complex engineering problems for its impact on sustainability with reference to economy, health, safety, legal framework, culture and environment. (WK1, WK5, and WK7)."
  ],
  [
   "PO7",
   "Ethics",
   "Apply ethical principles and commit to professional ethics, human values, diversity and inclusion; adhere to national & international laws. (WK9)."
  ],
  [
   "PO8",
   "Individual and Collaborative Team work",
   "Function effectively as an individual, and as a member or leader in diverse/multi-disciplinary teams."
  ],
  [
   "PO9",
   "Communication",
   "Communicate effectively and inclusively within the engineering community and society at large, such as being able to comprehend and write effective reports and design documentation, make effective presentations considering cultural, language, and learning differences."
  ],
  [
   "PO10",
   "Project Management and Finance",
   "Apply knowledge and understanding of engineering management principles and economic decision-making and apply these to one’s own work, as a member and leader in a team, and to manage projects and in multidisciplinary environments."
  ],
  [
   "PO11",
   "Life-Long Learning",
   "Recognize the need for, and have the preparation and ability for i) independent and life-long learning ii) adaptability to new and emerging technologies and iii) critical thinking in the broadest context of technological change. (WK8)"
  ]
 ],
 "psos": [
  [
   "PSO1",
   "Computing and Software Development",
   "Apply programming, algorithms, data structures, database management, and software engineering principles to design, develop, and implement efficient, scalable, and industry-oriented computing solutions."
  ],
  [
   "PSO2",
   "Emerging Technologies and Intelligent Solutions",
   "Integrate emerging technologies, including Artificial Intelligence, Machine Learning, Cloud Computing, and Data Analytics, to develop innovative, research-driven solutions for real-world problems with due consideration to ethical and societal requirements."
  ]
 ]
}


def statements():
    s = STATEMENTS
    ol = lambda xs: "<ol>" + "".join(f"<li>{escape(x)}</li>" for x in xs) + "</ol>"
    def rows(head, items):
        r = "".join(f'<tr><td><b>{escape(c)}</b></td><td><b>{escape(t)}:</b> {escape(x)}</td></tr>' for c, t, x in items)
        return f'<div class="table-wrap"><table><tr><th>{head}</th><th>Statement</th></tr>{r}</table></div>'
    return f"""
<section class="block" id="vmpeo">
<h2>Vision and Mission</h2>
<h4>Vision of the Institute</h4>
<p>{escape(s["institute_vision"])}</p>
<h4>Mission of the Institute</h4>
{ol(s["institute_mission"])}
<h4>Vision of the Department of CSE</h4>
<p>{escape(s["dept_vision"])}</p>
<h4>Mission of the Department of CSE</h4>
{ol(s["dept_mission"])}
<h2>Program Educational Objectives (PEOs)</h2>
{rows("PEO", s["peos"])}
<h2>Program Outcomes (POs)</h2>
{rows("PO", s["pos"])}
<h2>Program Specific Outcomes (PSOs)</h2>
{rows("PSO", s["psos"])}
</section>
"""


EXPERIMENTS = []


def exp(num, title, cos, tools, body):
    EXPERIMENTS.append((num, title, cos, tools, body))


# ---------------------------------------------------------------- experiments
exp(1, "Event Registration Form in HTML", "CO1", ["HTML5", "CSS", "JavaScript"], f"""
<h3>Aim</h3>
<p>To write a simple web application with an event registration form using HTML, CSS and JavaScript,
with client-side validation. This application is the sample project used in all later experiments.</p>
<h3>Requirements</h3>
<p>Any text editor (VS Code recommended) and a web browser (Chrome, Edge or Firefox).</p>
<h3>Theory</h3>
<ul>
<li><b>HTML</b> gives the structure: <code>&lt;form&gt;</code>, <code>&lt;input&gt;</code>, <code>&lt;select&gt;</code>, <code>&lt;textarea&gt;</code> and <code>&lt;button&gt;</code>.</li>
<li><b>CSS</b> controls the look: layout, colours and spacing.</li>
<li><b>JavaScript</b> checks the data before it is accepted. Here, the name must have 3+ letters, the email must have a valid format, the mobile number must be 10 digits starting with 6 to 9, and an event must be chosen.</li>
<li>Each input has a unique <code>id</code>. Selenium uses these ids to find the fields in Experiments 11 and 12.</li>
</ul>
<h3>Procedure</h3>
{steps([
 "Create a folder <code>DevOpsLab</code> and inside it <code>examples/exp01-registration-form</code>.",
 "Create <code>index.html</code> with the code below and save it.",
 "Open the file in a browser (double-click it, or use the VS Code <i>Live Server</i> extension).",
 "Click <b>Register</b> with empty fields and check that each error message appears.",
 "Fill in valid details and submit. A confirmation message must appear and the form must reset.",
])}
<h3>Program</h3>
{src("exp01-registration-form/index.html", "examples/exp01-registration-form/index.html")}
<h3>Output</h3>
{out('''Case 1: Click Register with all fields empty
  Name must have at least 3 letters.
  Enter a valid email address.
  Enter a valid 10-digit mobile number.
  Please choose an event.

Case 2: Name = Rama, Email = rama@example.com, Mobile = 9876543210, Event = Hackathon
  Thank you, Rama! You are registered for Hackathon.''', "Browser output")}
<div class="result"><b>Result:</b> An event registration form with client-side validation was created and tested in the browser.</div>
<h3>Viva questions</h3>
{viva([
 ("What is the difference between client-side and server-side validation?", "Client-side validation runs in the browser (JavaScript) and gives instant feedback. Server-side validation runs on the server and is mandatory for security, because client-side checks can be bypassed."),
 ("Why is the <code>novalidate</code> attribute used on the form?", "It turns off the browser's built-in pop-ups so that our own JavaScript messages are shown in a consistent way."),
 ("Why does <code>event.preventDefault()</code> appear in the submit handler?", "It stops the browser from reloading the page so that JavaScript can validate and show the result."),
 ("What does the regular expression <code>^[6-9]\\d{9}$</code> check?", "A 10-digit number whose first digit is 6, 7, 8 or 9 (Indian mobile format)."),
])}
""")

exp(2, "Basic Git and GitHub Commands", "CO2", ["Git", "GitHub"], f"""
<h3>Aim</h3>
<p>To install Git and practise the basic commands for tracking, branching and merging code, and for working with a GitHub remote.</p>
<h3>Theory</h3>
<p><b>Git</b> is a distributed version control system: every developer has the full history on their own machine.
<b>GitHub</b> is a hosting service for Git repositories that adds pull requests, issues and collaboration.</p>
<div class="table-wrap"><table>
<tr><th>Area</th><th>Meaning</th></tr>
<tr><td>Working directory</td><td>Files you are editing now</td></tr>
<tr><td>Staging area (index)</td><td>Changes chosen for the next commit (<code>git add</code>)</td></tr>
<tr><td>Local repository</td><td>Committed history in the <code>.git</code> folder (<code>git commit</code>)</td></tr>
<tr><td>Remote repository</td><td>Shared copy on GitHub (<code>git push</code> / <code>git pull</code>)</td></tr>
</table></div>
<h3>Installation</h3>
<ul>
<li><b>Windows:</b> download from <a href="https://git-scm.com/downloads" rel="noopener">git-scm.com/downloads</a> and keep the default options.</li>
<li><b>Ubuntu:</b> <code>sudo apt update &amp;&amp; sudo apt install git -y</code></li>
</ul>
{code('''$ git --version
$ git config --global user.name "Rama"
$ git config --global user.email "rama@example.com"
$ git config --global init.defaultBranch main
$ git config --list''', "Terminal: one-time setup")}
<h3>Commands practised</h3>
<div class="table-wrap"><table>
<tr><th>Command</th><th>Purpose</th></tr>
<tr><td><code>git init</code></td><td>Create a new repository in the current folder</td></tr>
<tr><td><code>git status</code></td><td>Show changed, staged and untracked files</td></tr>
<tr><td><code>git add &lt;file&gt;</code> / <code>git add .</code></td><td>Stage one file / all changes</td></tr>
<tr><td><code>git commit -m "msg"</code></td><td>Save staged changes as a commit</td></tr>
<tr><td><code>git log --oneline --graph</code></td><td>Show history in short form</td></tr>
<tr><td><code>git diff</code></td><td>Show unstaged changes line by line</td></tr>
<tr><td><code>git branch &lt;name&gt;</code></td><td>Create a branch</td></tr>
<tr><td><code>git switch &lt;name&gt;</code></td><td>Move to a branch (older form: <code>git checkout</code>)</td></tr>
<tr><td><code>git merge &lt;name&gt;</code></td><td>Merge a branch into the current branch</td></tr>
<tr><td><code>git remote add origin &lt;url&gt;</code></td><td>Link a GitHub repository</td></tr>
<tr><td><code>git push -u origin main</code></td><td>Upload commits to GitHub</td></tr>
<tr><td><code>git pull</code></td><td>Download and merge new commits from GitHub</td></tr>
<tr><td><code>git clone &lt;url&gt;</code></td><td>Copy a remote repository to your machine</td></tr>
<tr><td><code>git restore &lt;file&gt;</code></td><td>Discard unstaged changes in a file</td></tr>
</table></div>
<h3>Procedure and output</h3>
{code('''$ mkdir git-demo && cd git-demo
$ git init
$ echo "# My first repo" > README.md
$ git status''', "Terminal")}
{out('''Initialized empty Git repository in /home/rama/git-demo/.git/
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md

nothing added to commit but untracked files present (use "git add" to track)''')}
{code('''$ git add README.md
$ git commit -m "Add README"
$ git log --oneline''', "Terminal")}
{out('''[main (root-commit) 7a9a249] Add README
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
7a9a249 Add README''')}
{code('''$ git branch feature-login
$ git switch feature-login
$ echo "login page" > login.html
$ git add .
$ git commit -m "Add login page"
$ git switch main
$ git merge feature-login
$ git log --oneline --graph --all''', "Terminal: branching and merging")}
{out('''Switched to branch 'feature-login'
[feature-login 07c552c] Add login page
 1 file changed, 1 insertion(+)
 create mode 100644 login.html
Switched to branch 'main'
Updating 7a9a249..07c552c
Fast-forward
 login.html | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 login.html
* 07c552c Add login page
* 7a9a249 Add README''')}
<div class="note"><b>Note:</b> Commit ids (such as <code>7a9a249</code>) are hashes, so they will be different on your machine.</div>
<h4>Working with GitHub</h4>
{steps([
 "Sign in at <a href='https://github.com' rel='noopener'>github.com</a> and click <b>New repository</b>. Name it <code>git-demo</code> and leave it empty (no README).",
 "GitHub no longer accepts account passwords for Git. Create a <b>Personal Access Token</b> (Settings &rarr; Developer settings &rarr; Personal access tokens) or sign in through Git Credential Manager when Git asks.",
 "Link and push the local repository as shown below.",
])}
{code('''$ git remote add origin https://github.com/<your-user>/git-demo.git
$ git remote -v
$ git push -u origin main
$ git clone https://github.com/<your-user>/git-demo.git git-demo-copy''', "Terminal")}
{out('''origin  https://github.com/<your-user>/git-demo.git (fetch)
origin  https://github.com/<your-user>/git-demo.git (push)
To https://github.com/<your-user>/git-demo.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
Cloning into 'git-demo-copy'...''')}
<div class="result"><b>Result:</b> Git was installed and configured, and the basic local and remote commands were executed successfully.</div>
<h3>Viva questions</h3>
{viva([
 ("What is the difference between Git and GitHub?", "Git is the version control tool that runs locally. GitHub is a web service that hosts Git repositories and adds collaboration features."),
 ("What is the difference between <code>git pull</code> and <code>git fetch</code>?", "<code>fetch</code> only downloads new commits; <code>pull</code> downloads and then merges them into the current branch."),
 ("What is a fast-forward merge?", "When the target branch has no new commits, Git simply moves its pointer forward to the other branch's latest commit, without creating a merge commit."),
 ("What is a merge conflict and how is it resolved?", "Two branches changed the same lines. Git marks the lines with <code>&lt;&lt;&lt;&lt;&lt;&lt;&lt;</code>, <code>=======</code>, <code>&gt;&gt;&gt;&gt;&gt;&gt;&gt;</code>; you edit the file to the correct version, then <code>git add</code> and <code>git commit</code>."),
 ("What is <code>.gitignore</code>?", "A file listing patterns (for example <code>venv/</code>, <code>__pycache__/</code>) that Git must not track."),
])}
""")

exp(3, "Managing the Exercise 1 Source Code on GitHub", "CO2", ["Git", "GitHub", "Pull requests"], f"""
<h3>Aim</h3>
<p>To put the registration form from Experiment 1 under version control, publish it on GitHub, and change it through a feature branch and a pull request.</p>
<h3>Theory</h3>
<p>Teams rarely commit straight to <code>main</code>. The usual <b>GitHub flow</b> is: create a branch &rarr; commit &rarr; push &rarr; open a pull request (PR) &rarr; review &rarr; merge &rarr; delete the branch. This keeps <code>main</code> always working and gives a place for code review.</p>
<h3>Procedure</h3>
{steps([
 "On GitHub, create an empty repository named <code>DevOpsLab</code>.",
 "Create a <code>.gitignore</code> and commit the project.",
 "Push it to GitHub.",
 "Create a branch <code>feature/add-college-field</code>, add a College field to the form, commit and push the branch.",
 "On GitHub, click <b>Compare &amp; pull request</b>, write a description and click <b>Create pull request</b>.",
 "Review the <b>Files changed</b> tab, then <b>Merge pull request</b> and <b>Delete branch</b>.",
 "Update your local copy with <code>git pull</code>.",
])}
{code('''$ cd DevOpsLab
$ printf "venv/\\n__pycache__/\\n*.pyc\\n.pytest_cache/\\n" > .gitignore
$ git init
$ git add .
$ git commit -m "Add event registration form (Exercise 1)"
$ git remote add origin https://github.com/<your-user>/DevOpsLab.git
$ git push -u origin main''', "Terminal: publish the project")}
{code('''$ git switch -c feature/add-college-field
  # edit examples/exp01-registration-form/index.html and add:
  #   <label for="college">College</label>
  #   <input type="text" id="college" name="college">
$ git add examples/exp01-registration-form/index.html
$ git commit -m "Add college field to registration form"
$ git push -u origin feature/add-college-field''', "Terminal: feature branch")}
{out('''Switched to a new branch 'feature/add-college-field'
[feature/add-college-field 3c1e9d2] Add college field to registration form
 1 file changed, 2 insertions(+)
remote: Create a pull request for 'feature/add-college-field' on GitHub by visiting:
remote:      https://github.com/<your-user>/DevOpsLab/pull/new/feature/add-college-field
 * [new branch]      feature/add-college-field -> feature/add-college-field''')}
{code('''$ git switch main
$ git pull
$ git branch -d feature/add-college-field
$ git log --oneline''', "Terminal: after merging the PR on GitHub")}
{out('''Updating 5b8f0a1..9e44c7a
Fast-forward
 examples/exp01-registration-form/index.html | 2 ++
Deleted branch feature/add-college-field (was 3c1e9d2).
9e44c7a Merge pull request #1 from <your-user>/feature/add-college-field
3c1e9d2 Add college field to registration form
5b8f0a1 Add event registration form (Exercise 1)''')}
<div class="tip"><b>Tip:</b> Turn on GitHub Pages (Settings &rarr; Pages &rarr; Branch: <code>main</code>) to see the form live at <code>https://&lt;your-user&gt;.github.io/DevOpsLab/examples/exp01-registration-form/</code>.</div>
<div class="result"><b>Result:</b> The Exercise 1 source code was published on GitHub and changed through a branch, a pull request and a merge.</div>
<h3>Viva questions</h3>
{viva([
 ("What is a pull request?", "A request to merge one branch into another, with a page for discussion, review comments and automated checks."),
 ("What is the difference between a fork and a clone?", "A fork is a copy of a repository under your own GitHub account. A clone is a copy of a repository on your local machine."),
 ("Why should <code>main</code> be protected?", "Branch protection forces changes to go through reviewed PRs and passing checks, so <code>main</code> always stays deployable."),
 ("What does <code>git push -u</code> do?", "It pushes the branch and sets the remote branch as its upstream, so later <code>git push</code> and <code>git pull</code> need no arguments."),
])}
""")

exp(4, "Installing and Setting Up Jenkins", "CO3", ["Jenkins", "Java 21"], f"""
<h3>Aim</h3>
<p>To install Jenkins, unlock it, install the suggested plugins and create the first job.</p>
<h3>Theory</h3>
<p><b>Jenkins</b> is an open-source automation server written in Java. It watches the code repository and runs jobs (build, test, deploy) automatically. Current Jenkins LTS releases need <b>Java 17 or 21</b>. By default the web interface runs on port <b>8080</b>.</p>
<h3>Option A: Ubuntu (recommended for the lab)</h3>
{code('''$ sudo apt update
$ sudo apt install fontconfig openjdk-21-jre -y
$ java -version

$ sudo wget -O /etc/apt/keyrings/jenkins-keyring.asc \\
    https://pkg.jenkins.io/debian-stable/jenkins.io-2023.key
$ echo "deb [signed-by=/etc/apt/keyrings/jenkins-keyring.asc] https://pkg.jenkins.io/debian-stable binary/" \\
    | sudo tee /etc/apt/sources.list.d/jenkins.list > /dev/null
$ sudo apt update
$ sudo apt install jenkins -y
$ sudo systemctl enable --now jenkins
$ sudo systemctl status jenkins''', "Terminal")}
{out('''openjdk version "21.0.x" 2025-xx-xx
● jenkins.service - Jenkins Continuous Integration Server
     Loaded: loaded (/usr/lib/systemd/system/jenkins.service; enabled; preset: enabled)
     Active: active (running) since Thu 2026-12-11 10:15:42 IST; 12s ago''', "Sample output")}
<div class="note"><b>Note:</b> If the key URL changes, use the current command from <a href="https://www.jenkins.io/doc/book/installing/linux/" rel="noopener">jenkins.io/doc/book/installing/linux</a>.</div>
<h3>Option B: Windows</h3>
{steps([
 "Install a Java 21 JDK (for example Eclipse Temurin) and tick <i>Set JAVA_HOME</i>.",
 "Download the Windows LTS installer (.msi) from <a href='https://www.jenkins.io/download/' rel='noopener'>jenkins.io/download</a>.",
 "Run it, choose <i>Run service as LocalSystem</i>, keep port 8080 and finish the wizard.",
])}
<h3>Option C: Docker (any OS with Docker)</h3>
{code('''$ docker run -d --name jenkins -p 8080:8080 -p 50000:50000 \\
    -v jenkins_home:/var/jenkins_home jenkins/jenkins:lts-jdk21
$ docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword''', "Terminal")}
<h3>First-time setup</h3>
{steps([
 "Open <code>http://localhost:8080</code> in a browser.",
 "Get the unlock password: <code>sudo cat /var/lib/jenkins/secrets/initialAdminPassword</code> (Linux) or <code>C:\\ProgramData\\Jenkins\\.jenkins\\secrets\\initialAdminPassword</code> (Windows). Paste it and click <b>Continue</b>.",
 "Click <b>Install suggested plugins</b> (this includes Git and Pipeline).",
 "Create the first admin user and keep the Jenkins URL as <code>http://localhost:8080/</code>.",
 "Go to <b>Manage Jenkins &rarr; Plugins &rarr; Available</b> and also install <b>Docker Pipeline</b>.",
 "Create a test job: <b>New Item</b> &rarr; name <code>hello-job</code> &rarr; <b>Freestyle project</b> &rarr; Build Steps &rarr; <b>Execute shell</b> (Windows: <i>Execute Windows batch command</i>) with the command below &rarr; <b>Save</b> &rarr; <b>Build Now</b>.",
])}
{code('''echo "Hello from Jenkins, Rama!"
echo "Build number: $BUILD_NUMBER"''', "Execute shell")}
{out('''Started by user Rama
Running as SYSTEM
Building in workspace /var/lib/jenkins/workspace/hello-job
[hello-job] $ /bin/sh -xe /tmp/jenkins123.sh
+ echo Hello from Jenkins, Rama!
Hello from Jenkins, Rama!
+ echo Build number: 1
Build number: 1
Finished: SUCCESS''', "Console Output")}
<div class="result"><b>Result:</b> Jenkins was installed, unlocked and configured, and a freestyle job ran successfully.</div>
<h3>Viva questions</h3>
{viva([
 ("What is continuous integration?", "Developers merge code often, and every merge is built and tested automatically so that errors are found early."),
 ("What is the difference between a freestyle job and a pipeline job?", "A freestyle job is configured through web forms. A pipeline job is defined as code in a <code>Jenkinsfile</code>, which can be versioned with the project."),
 ("What are Jenkins agents?", "Machines that run builds for the Jenkins controller, so work can be spread across many systems."),
 ("Where does Jenkins keep its data?", "In <code>JENKINS_HOME</code>: <code>/var/lib/jenkins</code> on Linux, or the <code>jenkins_home</code> volume in Docker."),
])}
""")

exp(5, "CI/CD with a Jenkins Pipeline", "CO3", ["Jenkins Pipeline", "GitHub", "Docker", "pytest"], f"""
<h3>Aim</h3>
<p>To build a Jenkins pipeline that checks out the project from GitHub, installs dependencies, runs the tests, builds a Docker image and deploys it automatically.</p>
<h3>Theory</h3>
<ul>
<li><b>Continuous Integration (CI):</b> build and test on every change.</li>
<li><b>Continuous Delivery / Deployment (CD):</b> automatically package the tested build and release it to an environment.</li>
<li>A <b>declarative pipeline</b> is written in a <code>Jenkinsfile</code> made of <code>stages</code>, each with <code>steps</code>. <code>post</code> blocks run after the stages (always, on success, on failure).</li>
<li><b>Triggers:</b> <code>pollSCM</code> checks GitHub on a schedule; a <b>GitHub webhook</b> tells Jenkins immediately after every push.</li>
</ul>
<div class="note"><b>Before you start:</b> Experiment 7's app (<code>examples/exp07-flask-app</code>, with its tests) must be in your GitHub repository, and the Jenkins machine needs Python 3, Docker, and the <code>jenkins</code> user in the <code>docker</code> group (<code>sudo usermod -aG docker jenkins &amp;&amp; sudo systemctl restart jenkins</code>).</div>
<h3>Pipeline script</h3>
{src("exp05-jenkins/Jenkinsfile", "Jenkinsfile (place it at the root of the repository)")}
<h3>Procedure</h3>
{steps([
 "Replace <code>&lt;your-user&gt;</code> in the Jenkinsfile with your GitHub user name. Commit it to the root of <code>DevOpsLab</code> and push.",
 "In Jenkins: <b>New Item</b> &rarr; name <code>devopslab-pipeline</code> &rarr; <b>Pipeline</b> &rarr; OK.",
 "Under <b>Pipeline</b>, choose <b>Definition: Pipeline script from SCM</b>, <b>SCM: Git</b>, the repository URL, branch <code>*/main</code>, script path <code>Jenkinsfile</code>. Save.",
 "Click <b>Build Now</b>. Watch the stages in <b>Stage View</b> and open <b>Console Output</b>.",
 "Open <code>http://localhost:5000</code> to see the deployed app.",
 "Make a small change (for example the page heading), push it, and check that Jenkins builds it within 5 minutes.",
 "Optional webhook: in GitHub &rarr; Settings &rarr; Webhooks &rarr; Add webhook, Payload URL <code>http://&lt;jenkins-host&gt;:8080/github-webhook/</code>, content type <code>application/json</code>, and tick <i>GitHub hook trigger for GITScm polling</i> in the job. (Jenkins must be reachable from the internet for this.)",
 "Break a test on purpose (for example change an expected value), push, and observe that the pipeline stops at the <b>Test</b> stage and nothing is deployed.",
])}
<h3>Output</h3>
{out('''[Pipeline] stage (Checkout)
 > git fetch --no-tags --force --progress -- https://github.com/<your-user>/DevOpsLab.git
[Pipeline] stage (Build)
+ python3 -m venv venv
+ pip install -r requirements-dev.txt
Successfully installed Flask-3.1.3 gunicorn-27.0.1 pytest-9.2.0 ...
[Pipeline] stage (Test)
+ pytest -v --junitxml=test-results.xml
tests/test_app.py::test_home_page_loads PASSED                           [ 25%]
tests/test_app.py::test_health PASSED                                    [ 50%]
tests/test_app.py::test_valid_registration PASSED                        [ 75%]
tests/test_app.py::test_invalid_registration PASSED                      [100%]
============================== 4 passed in 0.10s ===============================
[Pipeline] stage (Docker Image)
+ docker build -t techfest-app:7 -t techfest-app:latest .
 => naming to docker.io/library/techfest-app:7
[Pipeline] stage (Deploy)
+ docker run -d --name techfest -p 5000:5000 techfest-app:7
+ sleep 5
+ curl -fs http://localhost:5000/health
{"status":"UP"}
Build 7 deployed: http://localhost:5000
Finished: SUCCESS''', "Console Output (abridged)")}
<div class="result"><b>Result:</b> A Jenkins pipeline was created that builds, tests, packages and deploys the application automatically on every change.</div>
<h3>Viva questions</h3>
{viva([
 ("What is the difference between continuous delivery and continuous deployment?", "In delivery, every tested build is ready to release but a person approves the release. In deployment, every passing build goes to production automatically."),
 ("Why is the Test stage placed before the Docker Image stage?", "So a broken build is never packaged or deployed: the pipeline stops at the first failing stage."),
 ("What does <code>H/5 * * * *</code> mean?", "Poll every 5 minutes; <code>H</code> spreads the start minute (hash) so that many jobs do not all run at the same second."),
 ("What is the use of the <code>junit</code> step?", "It reads the test report XML so Jenkins shows test counts, trends and failures for each build."),
])}
""")

exp(6, "Docker Commands for Images, Containers and Volumes", "CO4", ["Docker Engine / Docker Desktop"], f"""
<h3>Aim</h3>
<p>To install Docker and use its commands to manage images, containers and volumes.</p>
<h3>Theory</h3>
<div class="table-wrap"><table>
<tr><th>Term</th><th>Meaning</th></tr>
<tr><td>Image</td><td>A read-only template (app + libraries + OS files) built from a Dockerfile</td></tr>
<tr><td>Container</td><td>A running instance of an image, isolated from other processes</td></tr>
<tr><td>Registry</td><td>A store of images, for example Docker Hub</td></tr>
<tr><td>Volume</td><td>Storage managed by Docker that survives when a container is removed</td></tr>
<tr><td>Port mapping</td><td><code>-p host:container</code> makes a container port reachable from the host</td></tr>
</table></div>
<p>A container shares the host's kernel, so it starts in seconds and is much lighter than a virtual machine.</p>
<h3>Installation</h3>
<ul>
<li><b>Windows / macOS:</b> install <a href="https://www.docker.com/products/docker-desktop/" rel="noopener">Docker Desktop</a> (on Windows, with the WSL 2 backend).</li>
<li><b>Ubuntu:</b> <code>curl -fsSL https://get.docker.com | sudo sh</code>, then <code>sudo usermod -aG docker $USER</code> and log out and in again.</li>
</ul>
<h3>Procedure and output</h3>
<h4>1. Check the installation</h4>
{code('''$ docker --version
$ docker run --rm hello-world''', "Terminal")}
{out('''Docker version 29.10.1, build c48360f

Hello from Docker!
This message shows that your installation appears to be working correctly.''')}
<h4>2. Images</h4>
{code('''$ docker pull nginx:alpine
$ docker pull alpine
$ docker images''', "Terminal")}
{out('''REPOSITORY     TAG       SIZE
nginx          alpine    103MB
alpine         latest    13.1MB
hello-world    latest    25.9kB''')}
<h4>3. Containers</h4>
{code('''$ docker run -d --name web -p 8080:80 nginx:alpine
$ docker ps
$ curl http://localhost:8080
$ docker logs web
$ docker exec web nginx -v
$ docker exec -it web sh          # open a shell inside; type exit to leave
$ docker stop web
$ docker ps -a
$ docker start web
$ docker rm -f web''', "Terminal")}
{out('''f7000cf98546786eab7e7877709e3e72f3ef9ab841ada8c967c0ce48bddddb20
CONTAINER ID   IMAGE          STATUS         PORTS                  NAMES
f7000cf98546   nginx:alpine   Up 2 seconds   0.0.0.0:8080->80/tcp   web
...<title>Welcome to nginx!</title>...
nginx version: nginx/1.31.11
web''')}
<h4>4. Volumes</h4>
{code('''$ docker volume create mydata
$ docker volume ls
$ docker run --rm -v mydata:/data alpine sh -c 'echo "Hello Rama" > /data/msg.txt'
$ docker run --rm -v mydata:/data alpine cat /data/msg.txt
$ docker volume inspect mydata''', "Terminal")}
{out('''mydata
DRIVER    VOLUME NAME
local     mydata
Hello Rama''')}
<p>The second container is new, yet it reads the file written by the first one, because the data lives in the volume and not in the container.</p>
<h4>5. Clean up</h4>
{code('''$ docker container prune      # remove stopped containers
$ docker image prune          # remove dangling images
$ docker rmi hello-world      # remove one image
$ docker system df            # disk used by Docker''', "Terminal")}
<h3>Command summary</h3>
<div class="table-wrap"><table>
<tr><th>Command</th><th>Purpose</th></tr>
<tr><td><code>docker pull / images / rmi</code></td><td>Download / list / remove images</td></tr>
<tr><td><code>docker run -d -p --name -v -e</code></td><td>Start a container (detached, ports, name, volume, environment variable)</td></tr>
<tr><td><code>docker ps [-a]</code></td><td>List running [all] containers</td></tr>
<tr><td><code>docker logs / exec / inspect</code></td><td>Read output / run a command inside / show details</td></tr>
<tr><td><code>docker stop / start / rm</code></td><td>Stop / start / delete a container</td></tr>
<tr><td><code>docker volume create / ls / rm</code></td><td>Manage volumes</td></tr>
</table></div>
<div class="result"><b>Result:</b> Docker was installed, and images, containers and volumes were created, inspected and removed with Docker commands.</div>
<h3>Viva questions</h3>
{viva([
 ("How is a container different from a virtual machine?", "A VM runs a full guest OS on a hypervisor. A container shares the host kernel and isolates only the process, so it is smaller and starts faster."),
 ("What happens to data written inside a container when it is removed?", "It is lost, unless it was written to a volume or a bind mount."),
 ("What is the difference between <code>docker stop</code> and <code>docker kill</code>?", "<code>stop</code> sends SIGTERM and waits for a clean shutdown; <code>kill</code> sends SIGKILL immediately."),
 ("What does <code>-p 8080:80</code> mean?", "Port 8080 on the host is forwarded to port 80 inside the container."),
])}
""")

exp(7, "Building a Containerized Application with Docker", "CO4", ["Python 3.12", "Flask", "Gunicorn", "Docker"], f"""
<h3>Aim</h3>
<p>To build a small web application (the TechFest registration app with a Flask backend), write a Dockerfile for it, build the image and run it as a container.</p>
<h3>Theory</h3>
<p>A <b>Dockerfile</b> is a list of instructions that builds an image layer by layer:</p>
<div class="table-wrap"><table>
<tr><th>Instruction</th><th>Use</th></tr>
<tr><td><code>FROM</code></td><td>Base image</td></tr>
<tr><td><code>WORKDIR</code></td><td>Working folder inside the image</td></tr>
<tr><td><code>COPY</code></td><td>Copy files from the project into the image</td></tr>
<tr><td><code>RUN</code></td><td>Run a command at build time (install packages)</td></tr>
<tr><td><code>ENV</code></td><td>Set environment variables</td></tr>
<tr><td><code>EXPOSE</code></td><td>Document the port the app listens on</td></tr>
<tr><td><code>USER</code></td><td>Run as a non-root user (safer)</td></tr>
<tr><td><code>HEALTHCHECK</code></td><td>Command Docker runs to see if the app is healthy</td></tr>
<tr><td><code>CMD</code></td><td>Command run when the container starts</td></tr>
</table></div>
<p>Copying <code>requirements.txt</code> before the code means the dependency layer is reused from cache when only the code changes, so rebuilds are fast.</p>
<h3>Project structure</h3>
{code('''examples/exp07-flask-app/
├── app.py
├── templates/
│   └── index.html
├── tests/
│   └── test_app.py
├── requirements.txt
├── requirements-dev.txt
├── Dockerfile
└── .dockerignore''')}
<h3>Program</h3>
{src("exp07-flask-app/app.py", "app.py")}
{src("exp07-flask-app/templates/index.html", "templates/index.html")}
{src("exp07-flask-app/requirements.txt", "requirements.txt")}
{src("exp07-flask-app/Dockerfile", "Dockerfile")}
{src("exp07-flask-app/.dockerignore", ".dockerignore")}
{src("exp07-flask-app/tests/test_app.py", "tests/test_app.py")}
<h3>Procedure</h3>
{steps([
 "Optional local check without Docker: <code>python -m venv venv</code>, activate it, <code>pip install -r requirements-dev.txt</code>, then <code>pytest -v</code> and <code>python app.py</code>.",
 "Build the image and run the container as shown below.",
 "Open <code>http://localhost:5000</code>, register as Rama, and open <code>http://localhost:5000/registrations</code>.",
 "Optional: push the image to Docker Hub with <code>docker login</code>, <code>docker tag techfest-app:1.0 &lt;dockerhub-user&gt;/techfest-app:1.0</code> and <code>docker push &lt;dockerhub-user&gt;/techfest-app:1.0</code>.",
])}
{code('''$ cd examples/exp07-flask-app
$ python -m pytest -q
$ docker build -t techfest-app:1.0 .
$ docker images techfest-app
$ docker run -d --name techfest -p 5000:5000 techfest-app:1.0
$ docker ps
$ curl http://localhost:5000/health
$ curl -X POST http://localhost:5000/register -H "Content-Type: application/json" \\
    -d '{"name":"Rama","email":"rama@example.com","phone":"9876543210","event":"Hackathon"}'
$ docker logs techfest''', "Terminal")}
{out('''....                                                                     [100%]
4 passed in 0.10s
 => naming to docker.io/library/techfest-app:1.0
IMAGE              ID             DISK USAGE   CONTENT SIZE
techfest-app:1.0   ffdb63f97076        188MB         45.7MB
e4ba04dbaf466e10542f18411525a8c574f7e4a784a3102c17a773a1b8c77d9d
CONTAINER ID   IMAGE              STATUS                     PORTS                    NAMES
e4ba04dbaf46   techfest-app:1.0   Up 30 seconds (healthy)    0.0.0.0:5000->5000/tcp   techfest
{"status":"UP"}
{"count":1,"message":"Thank you, Rama! You are registered for Hackathon.","ok":true}
[2026-12-11 15:01:30 +0000] [1] [INFO] Starting gunicorn 27.0.1
[2026-12-11 15:01:30 +0000] [1] [INFO] Listening at: http://0.0.0.0:5000 (1)''')}
<div class="warn"><b>Windows note:</b> in Command Prompt, write the JSON with escaped double quotes, or simply test the form in the browser instead of using <code>curl</code>.</div>
<div class="note"><b>Design note:</b> registrations are kept in memory, so they are lost when the container restarts, and each copy of the app keeps its own list. That is fine for a lab; a real app stores them in a database (for example PostgreSQL in a second container).</div>
<div class="result"><b>Result:</b> A Flask application was containerized with a Dockerfile, built into an image and run successfully as a container.</div>
<h3>Viva questions</h3>
{viva([
 ("What is the difference between <code>CMD</code> and <code>RUN</code>?", "<code>RUN</code> executes while building the image; <code>CMD</code> is the default command when a container starts."),
 ("Why use <code>python:3.12-slim</code> instead of <code>python:3.12</code>?", "The slim image leaves out compilers and extra tools, so it is much smaller and has fewer security issues."),
 ("Why is Gunicorn used instead of <code>python app.py</code>?", "Flask's built-in server is only for development. Gunicorn is a production WSGI server that handles many requests reliably."),
 ("What is <code>.dockerignore</code> for?", "It keeps files like tests, virtual environments and <code>.git</code> out of the build context, so the image is smaller and builds are faster."),
])}
""")

exp(8, "Integrating Kubernetes (Minikube) with Docker", "CO4", ["Minikube", "kubectl", "Docker"], f"""
<h3>Aim</h3>
<p>To install Minikube and kubectl, start a local Kubernetes cluster that uses Docker as its driver, and deploy, expose and scale a containerized application.</p>
<h3>Theory</h3>
<p><b>Kubernetes</b> runs and manages containers across machines: it restarts failed containers, scales them and balances traffic. <b>Minikube</b> runs a one-node Kubernetes cluster on your laptop, here inside a Docker container. <b>kubectl</b> is the command-line client.</p>
<div class="table-wrap"><table>
<tr><th>Object</th><th>Purpose</th></tr>
<tr><td>Pod</td><td>Smallest unit; one or more containers that share network and storage</td></tr>
<tr><td>Deployment</td><td>Keeps the required number of pod replicas running and handles updates</td></tr>
<tr><td>ReplicaSet</td><td>Created by a Deployment to maintain the replica count</td></tr>
<tr><td>Service</td><td>A stable address that load-balances traffic to pods (ClusterIP, NodePort, LoadBalancer)</td></tr>
<tr><td>Node</td><td>A machine (here, the Minikube container) that runs pods</td></tr>
</table></div>
<h3>Installation</h3>
{code('''# Ubuntu (x86-64)
$ curl -LO https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl
$ sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl
$ curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
$ sudo install minikube-linux-amd64 /usr/local/bin/minikube

# Windows (PowerShell as Administrator)
> winget install Kubernetes.kubectl
> winget install Kubernetes.minikube''', "Terminal")}
<h3>Procedure and output</h3>
{code('''$ minikube start --driver=docker
$ minikube status
$ kubectl get nodes''', "Terminal")}
{out('''😄  minikube v1.3x.x on Ubuntu 24.04
✨  Using the docker driver based on user configuration
🔥  Creating docker container (CPUs=2, Memory=4000MB) ...
🐳  Preparing Kubernetes v1.3x.x on Docker ...
🏄  Done! kubectl is now configured to use "minikube" cluster and "default" namespace by default
minikube
type: Control Plane
host: Running
kubelet: Running
apiserver: Running
kubeconfig: Configured
NAME       STATUS   ROLES           AGE   VERSION
minikube   Ready    control-plane   40s   v1.3x.x''', "Sample output")}
{code('''$ kubectl create deployment web --image=nginx:alpine
$ kubectl get deployments,pods
$ kubectl expose deployment web --type=NodePort --port=80
$ kubectl get services
$ minikube service web --url
$ kubectl scale deployment web --replicas=3
$ kubectl get pods -o wide
$ kubectl delete pod <one-pod-name>      # watch Kubernetes replace it
$ kubectl get pods''', "Terminal")}
{out('''deployment.apps/web created
NAME                  READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/web   1/1     1            1           12s
NAME                       READY   STATUS    RESTARTS   AGE
pod/web-6c8f6f9d7b-4kq2x   1/1     Running   0          12s
service/web exposed
NAME         TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
kubernetes   ClusterIP   10.96.0.1       <none>        443/TCP        5m
web          NodePort    10.105.33.180   <none>        80:31245/TCP   4s
http://192.168.49.2:31245
deployment.apps/web scaled
NAME                       READY   STATUS    RESTARTS   AGE
web-6c8f6f9d7b-4kq2x       1/1     Running   0          2m
web-6c8f6f9d7b-8wzlm       1/1     Running   0          6s
web-6c8f6f9d7b-t7c9p       1/1     Running   0          6s''', "Sample output (names, IPs and ports differ)")}
<h4>How Docker and Minikube work together</h4>
<p>Images you build with your normal Docker are not inside the cluster. Use one of these methods:</p>
{code('''# Method 1: copy a local image into Minikube
$ minikube image load techfest-app:1.0

# Method 2: build directly inside Minikube's Docker daemon
$ eval $(minikube docker-env)          # PowerShell: & minikube -p minikube docker-env --shell powershell | Invoke-Expression
$ docker build -t techfest-app:1.0 examples/exp07-flask-app
$ minikube image ls | grep techfest''', "Terminal")}
{code('''$ minikube dashboard        # web UI for the cluster
$ kubectl delete service web
$ kubectl delete deployment web
$ minikube stop''', "Terminal: dashboard and clean up")}
<div class="result"><b>Result:</b> A Minikube cluster was started with the Docker driver, and an application was deployed, exposed, scaled and self-healed using kubectl.</div>
<h3>Viva questions</h3>
{viva([
 ("What is the difference between Docker and Kubernetes?", "Docker builds and runs containers on one machine. Kubernetes orchestrates many containers across many machines: scheduling, scaling, healing and networking."),
 ("What happens when you delete a pod that belongs to a Deployment?", "The ReplicaSet notices fewer pods than required and starts a new one automatically."),
 ("What is a NodePort service?", "It opens a port (30000 to 32767) on every node and forwards traffic from it to the matching pods."),
 ("Why is <code>minikube image load</code> needed?", "Minikube has its own container runtime, so images built on the host must be copied into it (or built inside it)."),
])}
""")

exp(9, "Automating the Exercise 7 App on Kubernetes", "CO4", ["Kubernetes YAML", "Minikube", "Bash"], f"""
<h3>Aim</h3>
<p>To run the containerized app from Experiment 7 on Kubernetes using declarative YAML files, and to automate build, load, deploy, rolling update and rollback with a script.</p>
<h3>Theory</h3>
<ul>
<li><b>Declarative configuration:</b> you describe the desired state in YAML and <code>kubectl apply</code> makes the cluster match it. The same command creates or updates.</li>
<li><b>Probes:</b> the <i>readiness</i> probe decides when a pod may receive traffic; the <i>liveness</i> probe restarts a pod that stops responding. Both call the app's <code>/health</code> URL.</li>
<li><b>Rolling update:</b> changing the image starts new pods and removes old ones gradually, so the app stays available. <code>kubectl rollout undo</code> returns to the previous version.</li>
<li><b>Resource requests/limits</b> tell the scheduler how much CPU and memory a pod needs and may use.</li>
</ul>
<h3>Manifests</h3>
{src("exp09-kubernetes/deployment.yaml", "examples/exp09-kubernetes/deployment.yaml")}
{src("exp09-kubernetes/service.yaml", "examples/exp09-kubernetes/service.yaml")}
<h3>Automation script</h3>
{src("exp09-kubernetes/deploy.sh", "examples/exp09-kubernetes/deploy.sh")}
<div class="note"><b>Windows:</b> run the script in Git Bash or WSL, or type the same commands one by one in PowerShell.</div>
<h3>Procedure and output</h3>
{code('''$ cd examples/exp09-kubernetes
$ ./deploy.sh 1.0''', "Terminal: first deployment")}
{out('''==> Checking Minikube
==> Building techfest-app:1.0
==> Loading image into Minikube
==> Applying manifests
deployment.apps/techfest-app created
service/techfest-service created
==> Rolling out techfest-app:1.0
deployment "techfest-app" successfully rolled out
NAME                            READY   STATUS    RESTARTS   AGE   IP           NODE
techfest-app-7d9c5b8f6d-9xk2p   1/1     Running   0          15s   10.244.0.7   minikube
techfest-app-7d9c5b8f6d-qm4lz   1/1     Running   0          15s   10.244.0.8   minikube
==> App URL: http://192.168.49.2:30080''', "Sample output")}
<p>Open the URL and register. The page footer shows <i>Version 1.0</i>.</p>
<h4>Rolling update to version 1.1</h4>
{code('''# change something visible in templates/index.html (for example the heading), then
$ ./deploy.sh 1.1
$ kubectl rollout history deployment/techfest-app''', "Terminal")}
{out('''deployment "techfest-app" successfully rolled out
REVISION  CHANGE-CAUSE
1         <none>
2         <none>
3         <none>''', "Sample output")}
<h4>Rollback, scaling and self-healing</h4>
{code('''$ kubectl rollout undo deployment/techfest-app
$ kubectl scale deployment techfest-app --replicas=4
$ kubectl get pods -l app=techfest
$ kubectl describe deployment techfest-app | grep -E "Replicas|Image"
$ kubectl logs -l app=techfest --tail=5''', "Terminal")}
{out('''deployment.apps/techfest-app rolled back
deployment.apps/techfest-app scaled
NAME                            READY   STATUS    RESTARTS   AGE
techfest-app-7d9c5b8f6d-9xk2p   1/1     Running   0          6m
techfest-app-7d9c5b8f6d-qm4lz   1/1     Running   0          6m
techfest-app-7d9c5b8f6d-r2v8n   1/1     Running   0          5s
techfest-app-7d9c5b8f6d-z6hcw   1/1     Running   0          5s
Replicas:               4 desired | 4 updated | 4 total | 4 available | 0 unavailable
    Image:      techfest-app:1.0''', "Sample output")}
<div class="tip"><b>Extend it:</b> add a <i>Deploy to Kubernetes</i> stage to the Jenkinsfile of Experiment 5 that runs <code>./examples/exp09-kubernetes/deploy.sh $BUILD_NUMBER</code>. Every push is then tested and rolled out to the cluster automatically.</div>
{code('''$ kubectl delete -f deployment.yaml -f service.yaml''', "Terminal: clean up")}
<div class="result"><b>Result:</b> The Experiment 7 application was deployed to Kubernetes with YAML manifests, and its build, deployment, rolling update and rollback were automated.</div>
<h3>Viva questions</h3>
{viva([
 ("What is the difference between <code>kubectl create</code> and <code>kubectl apply</code>?", "<code>create</code> fails if the object exists. <code>apply</code> creates or updates objects to match the file, so it can be run again and again."),
 ("Why is <code>imagePullPolicy: IfNotPresent</code> set?", "So Kubernetes uses the image already loaded into Minikube instead of trying to download it from a registry."),
 ("What is the difference between a readiness probe and a liveness probe?", "Readiness controls whether the pod receives traffic; liveness restarts the container when it stops responding."),
 ("With 2 replicas, why might <code>/registrations</code> show different lists?", "Each pod keeps its own in-memory list and the Service sends requests to either pod. Shared state needs a database."),
])}
""")

exp(10, "Installing and Exploring Selenium", "CO5", ["Python", "Selenium 4", "Chrome"], f"""
<h3>Aim</h3>
<p>To install Selenium WebDriver for Python and write a first automation script that opens a web page, fills a field, clicks a button and checks the result.</p>
<h3>Theory</h3>
<ul>
<li><b>Selenium WebDriver</b> controls a real browser from code, the way a user would. It is used for automated functional (UI) testing.</li>
<li>The suite also has <b>Selenium IDE</b> (a record-and-playback browser extension) and <b>Selenium Grid</b> (runs tests on many browsers and machines in parallel).</li>
<li>Since version 4.6, <b>Selenium Manager</b> downloads the matching driver (chromedriver, geckodriver) automatically. No manual driver setup is needed.</li>
<li>Elements are found with locators: <code>By.ID</code>, <code>By.NAME</code>, <code>By.CSS_SELECTOR</code>, <code>By.XPATH</code>, <code>By.LINK_TEXT</code>, <code>By.TAG_NAME</code>, <code>By.CLASS_NAME</code>.</li>
</ul>
<h3>Installation</h3>
{code('''$ python --version                     # 3.9 or newer
$ python -m venv venv
$ source venv/bin/activate              # Windows: venv\\Scripts\\activate
$ pip install selenium pytest
$ pip show selenium''', "Terminal")}
{out('''Name: selenium
Version: 4.55.0
Summary: Official Python bindings for Selenium WebDriver''', "Sample output")}
<p>Install Google Chrome (or use Firefox with <code>webdriver.Firefox()</code>).</p>
<h3>Program</h3>
{src("exp10-selenium/first_test.py", "examples/exp10-selenium/first_test.py")}
{code('''$ python first_test.py''', "Terminal")}
{out('''Title : Web form
Result: Received!
Test passed''')}
<h3>Exploring the main WebDriver commands</h3>
<div class="table-wrap"><table>
<tr><th>Command</th><th>Purpose</th></tr>
<tr><td><code>driver.get(url)</code></td><td>Open a page</td></tr>
<tr><td><code>driver.title</code>, <code>driver.current_url</code></td><td>Read the page title / address</td></tr>
<tr><td><code>find_element(By.ID, "x")</code> / <code>find_elements(...)</code></td><td>Find one / all matching elements</td></tr>
<tr><td><code>send_keys()</code>, <code>click()</code>, <code>clear()</code></td><td>Type, click, empty a field</td></tr>
<tr><td><code>element.text</code>, <code>get_attribute("value")</code></td><td>Read text / an attribute</td></tr>
<tr><td><code>Select(el).select_by_visible_text()</code></td><td>Choose from a drop-down</td></tr>
<tr><td><code>WebDriverWait(driver, 10).until(...)</code></td><td>Explicit wait for a condition</td></tr>
<tr><td><code>driver.save_screenshot("x.png")</code></td><td>Take a screenshot</td></tr>
<tr><td><code>driver.back()</code>, <code>forward()</code>, <code>refresh()</code></td><td>Browser navigation</td></tr>
<tr><td><code>driver.quit()</code></td><td>Close the browser and end the session</td></tr>
</table></div>
<div class="warn"><b>Common error:</b> <code>NoSuchElementException</code> usually means the element was not loaded yet or the locator is wrong. Use an explicit wait, and check the id in the browser's <i>Inspect</i> panel.</div>
<div class="result"><b>Result:</b> Selenium WebDriver was installed and a first browser automation script ran successfully.</div>
<h3>Viva questions</h3>
{viva([
 ("What is the difference between an implicit and an explicit wait?", "An implicit wait applies a fixed timeout to every element search. An explicit wait (<code>WebDriverWait</code>) waits for one specific condition, which is more precise."),
 ("Which locator is preferred and why?", "<code>By.ID</code>, because ids are unique and fast. XPath is flexible but slower and breaks easily when the page changes."),
 ("What is headless mode?", "The browser runs without a window. It is used on servers and in CI pipelines such as Jenkins."),
 ("What is the difference between <code>close()</code> and <code>quit()</code>?", "<code>close()</code> closes the current window; <code>quit()</code> closes all windows and ends the driver session."),
])}
""")

exp(11, "Testing a JavaScript Page with Selenium", "CO5", ["Selenium", "unittest", "JavaScript"], f"""
<h3>Aim</h3>
<p>To write a simple JavaScript program (a calculator page) and test its behaviour, including edge cases, with Selenium and Python's <code>unittest</code> framework.</p>
<h3>Theory</h3>
<ul>
<li>JavaScript logic runs in the browser, so a test must drive a real browser to check what the user actually sees.</li>
<li><code>unittest</code> provides test classes, <code>setUpClass</code>/<code>tearDownClass</code> (run once for the whole class), and assertions such as <code>assertEqual</code>.</li>
<li>Good test cases cover normal values, boundary values and invalid input (divide by zero, empty fields).</li>
</ul>
<h3>Program: page under test</h3>
{src("exp11-js-testing/calculator.html", "examples/exp11-js-testing/calculator.html")}
<h3>Program: Selenium test</h3>
{src("exp11-js-testing/test_calculator.py", "examples/exp11-js-testing/test_calculator.py")}
<h3>Test cases</h3>
<div class="table-wrap"><table>
<tr><th>ID</th><th>Input</th><th>Expected result</th></tr>
<tr><td>TC1</td><td>12 + 8</td><td>Result: 20</td></tr>
<tr><td>TC2</td><td>10 - 4</td><td>Result: 6</td></tr>
<tr><td>TC3</td><td>6 * 7</td><td>Result: 42</td></tr>
<tr><td>TC4</td><td>9 / 2</td><td>Result: 4.5</td></tr>
<tr><td>TC5</td><td>5 / 0</td><td>Result: Cannot divide by zero</td></tr>
<tr><td>TC6</td><td>(empty) + 3</td><td>Please enter both numbers</td></tr>
</table></div>
<h3>Procedure and output</h3>
{code('''$ cd examples/exp11-js-testing
$ python test_calculator.py''', "Terminal")}
{out('''test_addition (__main__.CalculatorTest.test_addition) ... ok
test_divide_by_zero (__main__.CalculatorTest.test_divide_by_zero) ... ok
test_division (__main__.CalculatorTest.test_division) ... ok
test_empty_input (__main__.CalculatorTest.test_empty_input) ... ok
test_multiplication (__main__.CalculatorTest.test_multiplication) ... ok
test_subtraction (__main__.CalculatorTest.test_subtraction) ... ok

----------------------------------------------------------------------
Ran 6 tests in 2.418s

OK''')}
<p>To see a failure, change <code>return a + b;</code> to <code>return a - b;</code> in the page and run the test again: <code>test_addition</code> fails with <code>AssertionError: 'Result: 4' != 'Result: 20'</code>.</p>
<div class="result"><b>Result:</b> A JavaScript calculator was tested with Selenium and unittest, and all six test cases passed.</div>
<h3>Viva questions</h3>
{viva([
 ("Why use <code>setUpClass</code> instead of <code>setUp</code> here?", "Starting a browser is slow. <code>setUpClass</code> starts it once for all tests; <code>setUp</code> would start it before every test."),
 ("How do you select an option from a drop-down in Selenium?", "Wrap the element in <code>Select</code> and call <code>select_by_value</code>, <code>select_by_visible_text</code> or <code>select_by_index</code>."),
 ("How can Selenium run JavaScript directly?", "With <code>driver.execute_script(\"return calculate(2, 3, '+');\")</code>, which returns the value to Python."),
 ("What is the difference between unit testing and UI testing?", "Unit tests check one function in isolation and are fast. UI tests check the whole page through the browser, as a user sees it."),
])}
""")

exp(12, "Selenium Test Cases for the Containerized App", "CO5", ["Selenium", "pytest", "Docker / Minikube"], f"""
<h3>Aim</h3>
<p>To write end-to-end Selenium test cases for the containerized registration app from Experiment 7 and run them against the app running in Docker or Kubernetes.</p>
<h3>Theory</h3>
<ul>
<li><b>End-to-end (E2E) tests</b> check the full path: browser &rarr; JavaScript &rarr; HTTP &rarr; Flask &rarr; response shown on the page.</li>
<li><b>pytest fixtures</b> prepare shared resources. Here one browser (<code>scope="module"</code>) is shared by all tests in the file.</li>
<li>The page sends the form with <code>fetch()</code>, so the answer arrives a moment later. <code>WebDriverWait</code> waits for the message instead of using a fixed <code>sleep</code>.</li>
<li>The app address comes from the <code>APP_URL</code> environment variable, so the same tests run against Docker, Minikube or a test server.</li>
</ul>
<h3>Program</h3>
{src("exp12-selenium-app/test_registration_app.py", "examples/exp12-selenium-app/test_registration_app.py")}
<h3>Test cases</h3>
<div class="table-wrap"><table>
<tr><th>ID</th><th>Scenario</th><th>Expected result</th></tr>
<tr><td>TC1</td><td>Open the home page</td><td>Title contains "TechFest 2026"</td></tr>
<tr><td>TC2</td><td>Read the event drop-down</td><td>All 4 events are listed in order</td></tr>
<tr><td>TC3</td><td>Valid details for Rama</td><td>"Thank you, Rama! You are registered for Hackathon."</td></tr>
<tr><td>TC4</td><td>Invalid email <code>rama@</code></td><td>"Enter a valid email address."</td></tr>
<tr><td>TC5</td><td>No event chosen</td><td>"Please choose an event."</td></tr>
<tr><td>TC6</td><td>Open <code>/health</code></td><td><code>{{"status":"UP"}}</code></td></tr>
</table></div>
<h3>Procedure and output</h3>
{code('''# 1. Start the app (from Experiment 7)
$ docker run -d --name techfest -p 5000:5000 techfest-app:1.0

# 2. Run the tests
$ cd examples/exp12-selenium-app
$ APP_URL=http://localhost:5000 pytest -v test_registration_app.py
#   Windows PowerShell:  $env:APP_URL="http://localhost:5000"; pytest -v test_registration_app.py

# 3. Against Minikube (Experiment 9)
$ APP_URL=$(minikube service techfest-service --url) pytest -v test_registration_app.py''', "Terminal")}
{out('''============================= test session starts =============================
collected 6 items

test_registration_app.py::test_page_title PASSED                         [ 16%]
test_registration_app.py::test_all_events_listed PASSED                  [ 33%]
test_registration_app.py::test_valid_registration PASSED                 [ 50%]
test_registration_app.py::test_invalid_email PASSED                      [ 66%]
test_registration_app.py::test_missing_event PASSED                      [ 83%]
test_registration_app.py::test_health_endpoint PASSED                    [100%]

============================== 6 passed in 4.87s ==============================''')}
<div class="tip"><b>Complete the DevOps loop:</b> add a <i>UI Tests</i> stage after <i>Deploy</i> in the Jenkinsfile:
<code>sh 'pip install selenium pytest &amp;&amp; APP_URL=http://localhost:5000 pytest examples/exp12-selenium-app --junitxml=ui-results.xml'</code>.
Every push is then built, unit-tested, containerized, deployed and checked through the browser automatically.</div>
<div class="result"><b>Result:</b> Selenium end-to-end test cases were written for the containerized application and passed against the running container.</div>
<h3>Viva questions</h3>
{viva([
 ("What is end-to-end testing?", "Testing the whole application from the user's side, through the real UI, backend and network, rather than one part at a time."),
 ("Why is <code>APP_URL</code> read from an environment variable?", "So the same test file can run against any environment (local Docker, Minikube, staging) without editing the code."),
 ("Why not use <code>time.sleep(3)</code> after clicking Register?", "A fixed sleep is either too short (flaky test) or too long (slow test). An explicit wait continues as soon as the message appears."),
 ("What is the role of Selenium Grid in CI?", "It runs the same tests on many browsers and machines in parallel, for example Chrome and Firefox containers started by the pipeline."),
])}
""")


# ---------------------------------------------------------------- page
def nav():
    items = "".join(
        f'<li><a href="#exp{n}"><span class="num">{n:02d}</span><span>{escape(t)}</span></a></li>'
        for n, t, *_ in EXPERIMENTS)
    return f"""
<input id="navFilter" type="search" placeholder="Search experiments" aria-label="Search experiments">
<div class="group">Course</div>
<ul>
<li><a href="#about"><span class="num">&bull;</span><span>About this manual</span></a></li>
<li><a href="#vmpeo"><span class="num">&bull;</span><span>Vision, mission, PEOs, POs, PSOs</span></a></li>
<li><a href="#outcomes"><span class="num">&bull;</span><span>Objectives and outcomes</span></a></li>
<li><a href="#index"><span class="num">&bull;</span><span>List of experiments</span></a></li>
<li><a href="#setup"><span class="num">&bull;</span><span>Lab setup</span></a></li>
</ul>
<div class="group">Experiments</div>
<ul>{items}</ul>
<div class="group">More</div>
<ul>
<li><a href="#books"><span class="num">&bull;</span><span>Books and references</span></a></li>
</ul>"""


def index_table():
    rows = "".join(
        f'<tr><td>{n}</td><td><a href="#exp{n}">{escape(t)}</a></td><td>{c}</td><td>{escape(", ".join(tools))}</td></tr>'
        for n, t, c, tools, _ in EXPERIMENTS)
    return f'<div class="table-wrap"><table><tr><th>No.</th><th>Experiment</th><th>CO</th><th>Tools</th></tr>{rows}</table></div>'


def articles():
    html = []
    for n, t, c, tools, body in EXPERIMENTS:
        chips = "".join(f'<span class="chip">{escape(x)}</span>' for x in [c, *tools])
        html.append(f"""
<article class="exp" id="exp{n}">
<header><div class="tag">Experiment {n}</div><h2>{escape(t)}</h2><div class="chips">{chips}</div></header>
{body}
</article>""")
    return "\n".join(html)


PAGE = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DevOps Lab Manual | B.Tech CSE III Year II Semester</title>
<meta name="description" content="DevOps lab manual with 12 experiments: Git, GitHub, Jenkins CI/CD, Docker, Kubernetes (Minikube) and Selenium, with complete code and expected outputs.">
<meta name="theme-color" content="#1f5fd1">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='%231f5fd1'/><text x='50%25' y='58%25' font-size='30' font-family='Arial' font-weight='700' fill='white' text-anchor='middle'>Ops</text></svg>">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="topbar">
  <button class="icon-btn" id="menuBtn" type="button" aria-label="Open menu">&#9776; Menu</button>
  <a class="brand" href="#top">DevOps <span>Lab Manual</span></a>
  <div class="spacer"></div>
  <a class="icon-btn" href="https://github.com/ramesh28kore/DevOpsLab" rel="noopener" style="text-decoration:none">Code</a>
  <button class="icon-btn" id="themeBtn" type="button" aria-label="Switch light or dark theme">Theme</button>
  <button class="icon-btn" type="button" onclick="window.print()">Print</button>
</header>
<div class="layout" id="top">
<nav class="sidebar" aria-label="Contents">{nav()}</nav>
<main>
<div class="hero" id="about">
  <h1>DevOps Lab Manual</h1>
  <p>B.Tech Computer Science and Engineering, III Year II Semester</p>
  <p>Twelve hands-on experiments that take one small web app through the full DevOps cycle: code &rarr; version control &rarr; CI/CD &rarr; containers &rarr; orchestration &rarr; automated testing.</p>
  <div class="meta">
    <div><b>Course</b>DevOps Lab</div>
    <div><b>L-T-P-C</b>0-0-2-1</div>
    <div><b>Prerequisite</b>Software Engineering</div>
    <div><b>Code language</b>Python, HTML/JS</div>
    <div><b>Prepared by</b>K. Ramesh, Asst. Prof., CSE</div>
  </div>
</div>

{statements()}
<section class="block" id="outcomes">
<h2>Course objectives</h2>
<ol>
<li>Understand DevOps culture and practices, and how they shorten the path from code to production.</li>
<li>Use Git and GitHub for source code management and team collaboration.</li>
<li>Automate build, test and deployment with a Jenkins CI/CD pipeline.</li>
<li>Package applications with Docker and run them on Kubernetes.</li>
<li>Automate browser-based testing with Selenium.</li>
</ol>
<h2>Course outcomes</h2>
<p>After completing the lab, the student will be able to:</p>
<div class="table-wrap"><table>
<tr><th>CO</th><th>Outcome</th><th>Bloom's level</th><th>Experiments</th></tr>
<tr><td>CO1</td><td>Explain DevOps principles and build a sample web application for the pipeline</td><td>L2, L3</td><td>1</td></tr>
<tr><td>CO2</td><td>Manage source code with Git and GitHub, including branches and pull requests</td><td>L3</td><td>2, 3</td></tr>
<tr><td>CO3</td><td>Set up Jenkins and build a CI/CD pipeline</td><td>L3, L4</td><td>4, 5</td></tr>
<tr><td>CO4</td><td>Containerize an application with Docker and deploy it on Kubernetes</td><td>L3, L4</td><td>6, 7, 8, 9</td></tr>
<tr><td>CO5</td><td>Design and run automated UI test cases with Selenium</td><td>L3, L5</td><td>10, 11, 12</td></tr>
</table></div>
</section>

<section class="block" id="index">
<h2>List of experiments</h2>
{index_table()}
<div class="note"><b>How the experiments connect:</b> Experiment 1 builds a registration form &rarr; 2 and 3 put it on GitHub &rarr; 7 turns it into a Flask app in a Docker image &rarr; 5 builds, tests and deploys it with Jenkins &rarr; 9 runs it on Kubernetes &rarr; 12 tests it through the browser with Selenium.</div>
</section>

<section class="block" id="setup">
<h2>Lab setup</h2>
<div class="table-wrap"><table>
<tr><th>Item</th><th>Requirement</th></tr>
<tr><td>Hardware</td><td>64-bit CPU with virtualization enabled in BIOS, 8 GB RAM (16 GB better), 30 GB free disk</td></tr>
<tr><td>Operating system</td><td>Ubuntu 22.04/24.04 or Windows 10/11 (with WSL 2 for Docker)</td></tr>
<tr><td>Software</td><td>VS Code, Git, Python 3.10+, Java 21, Jenkins LTS, Docker, Minikube, kubectl, Google Chrome</td></tr>
<tr><td>Accounts</td><td>GitHub (required), Docker Hub (optional)</td></tr>
</table></div>
<p>All program files used below are in the <a href="https://github.com/ramesh28kore/DevOpsLab" rel="noopener">DevOpsLab repository</a>. Get them with:</p>
{code('''$ git clone https://github.com/ramesh28kore/DevOpsLab.git
$ cd DevOpsLab/examples''', "Terminal")}
<div class="note"><b>Reading this manual:</b> lines starting with <code>$</code> are commands (type them without the <code>$</code>; the Copy button removes it). Green boxes show the expected output. Ids, hashes, IP addresses and times will be different on your machine.</div>
</section>

{articles()}

<section class="block" id="books">
<h2>Books and references</h2>
<h4>Text book</h4>
<ol><li>Joakim Verona, <i>Practical DevOps</i>, Packt Publishing, 2016.</li></ol>
<h4>Reference books</h4>
<ol>
<li>Deepak Gaikwad and Viral Thakkar, <i>DevOps Tools from Practitioner's Viewpoint</i>, Wiley.</li>
<li>Len Bass, Ingo Weber and Liming Zhu, <i>DevOps: A Software Architect's Perspective</i>, Addison-Wesley.</li>
</ol>
<h4>Official documentation</h4>
<ul>
<li><a href="https://git-scm.com/doc" rel="noopener">Git documentation</a> and <a href="https://docs.github.com" rel="noopener">GitHub Docs</a></li>
<li><a href="https://www.jenkins.io/doc/" rel="noopener">Jenkins User Documentation</a></li>
<li><a href="https://docs.docker.com" rel="noopener">Docker Docs</a></li>
<li><a href="https://kubernetes.io/docs/" rel="noopener">Kubernetes Documentation</a> and <a href="https://minikube.sigs.k8s.io/docs/" rel="noopener">Minikube</a></li>
<li><a href="https://www.selenium.dev/documentation/" rel="noopener">Selenium Documentation</a></li>
</ul>
<p class="note">The list of experiments follows the DevOps Lab syllabus for B.Tech CSE III-II. The explanations, programs and outputs on this page were written for this manual.</p>
</section>

<footer class="site">DevOps Lab Manual &middot; Prepared by K. Ramesh, Assistant Professor, CSE</footer>
</main>
</div>
<button class="icon-btn toTop" id="toTop" type="button" aria-label="Back to top">&uarr; Top</button>
<script src="assets/app.js"></script>
</body>
</html>
"""

if __name__ == "__main__":
    (ROOT / "index.html").write_text(PAGE, encoding="utf-8")
    print(f"index.html written: {len(PAGE):,} bytes, {len(EXPERIMENTS)} experiments")
