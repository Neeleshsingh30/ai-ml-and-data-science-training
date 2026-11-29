# Git and GitHub: Complete Beginner's Guide

A step-by-step guide to understanding Git and GitHub, installing Git,
creating a GitHub account, creating your first repository, and uploading
(pushing) your project to GitHub.

------------------------------------------------------------------------

## Table of Contents

1.  [Learning Objectives](#learning-objectives)
2.  [What Is Git?](#what-is-git)
3.  [What Is GitHub?](#what-is-github)
4.  [Git vs GitHub](#git-vs-github)
5.  [Important Git Terminology](#important-git-terminology)
6.  [Installing Git](#installing-git)
7.  [Creating a GitHub Account](#creating-a-github-account)
8.  [Creating Your First GitHub
    Repository](#creating-your-first-github-repository)
9.  [Preparing a Project on Your
    Computer](#preparing-a-project-on-your-computer)
10. [Pushing Your Project to GitHub](#pushing-your-project-to-github)
11. [Understanding the Git Workflow](#understanding-the-git-workflow)
12. [Useful Git Commands](#useful-git-commands)
13. [Common Errors and Solutions](#common-errors-and-solutions)
14. [Best Practices](#best-practices)
15. [Practice Exercise](#practice-exercise)
16. [Quick Revision](#quick-revision)

------------------------------------------------------------------------

## Learning Objectives

After completing this guide, you should be able to:

-   Explain the purpose of Git and GitHub.
-   Understand the difference between Git and GitHub.
-   Install Git on Windows, macOS, or Linux.
-   Create and configure a GitHub account.
-   Create a repository on GitHub.
-   Track project files using Git.
-   Commit changes and push them to GitHub.
-   Verify that your project has been uploaded successfully.

## What Is Git?

**Git is a free, open-source version control system (VCS)**. It helps
developers track changes made to files over time.

Imagine you are working on a Python project. You make changes to your
code every day. Sometimes a new change introduces a bug, and you want to
return to an earlier working version. Git helps you save checkpoints of
your project so that you can review or restore earlier versions.

### Why do we use Git?

1.  **Track changes:** See what changed in your files.
2.  **Version history:** Maintain a history of saved project versions.
3.  **Restore earlier work:** Return to a previous commit when required.
4.  **Collaboration:** Multiple developers can work on the same project.
5.  **Branching:** Develop a new feature separately without directly
    changing the main version.
6.  **Backup workflow:** Share a copy of your version-controlled project
    with a remote hosting service such as GitHub.

### Example

Suppose you are building a student management system:

-   Version 1: Add student registration.
-   Version 2: Add student login.
-   Version 3: Add attendance management.
-   Version 4: Fix a login bug.

Git can record these changes as separate commits. You can inspect the
history and understand when and why each change was made.

## What Is GitHub?

**GitHub is an online platform for hosting and collaborating on Git
repositories.**

Git runs on your computer and tracks changes. GitHub lets you store your
Git repository online, share it with others, review code, and
collaborate with other developers.

### Why do developers use GitHub?

-   **Online code hosting:** Store project repositories online.
-   **Collaboration:** Work with teammates on shared projects.
-   **Portfolio:** Showcase projects to recruiters and other developers.
-   **Pull requests:** Propose and review changes before merging them.
-   **Issue tracking:** Report bugs and plan improvements.
-   **Documentation:** Explain a project using files such as
    `README.md`.
-   **Open-source contribution:** Contribute to publicly available
    projects.

Website: <https://github.com/>

## Git vs GitHub

  -----------------------------------------------------------------------
  Git                                 GitHub
  ----------------------------------- -----------------------------------
  A version control system.           An online platform for hosting Git
                                      repositories.

  Installed on your computer.         Accessed through a website or
                                      supported tools.

  Tracks file changes and commits.    Stores remote repositories and
                                      supports collaboration.

  Can work locally without an         Requires an internet connection for
  internet connection.                online operations.

  Developed originally by Linus       A platform owned by Microsoft.
  Torvalds.                           
  -----------------------------------------------------------------------

**Simple example:** Git is the tool that records your project's history.
GitHub is an online place where you can store and share that Git-managed
project.

## Important Git Terminology

  -----------------------------------------------------------------------
  Term                                Meaning
  ----------------------------------- -----------------------------------
  Repository (repo)                   A project folder tracked by Git,
                                      including its history.

  Working directory                   The files and folders you are
                                      currently editing.

  Staging area                        The area where you select changes
                                      for the next commit.

  Commit                              A saved checkpoint in the
                                      repository's history.

  Branch                              An independent line of development.

  Main                                The commonly used default branch
                                      name.

  Remote                              A reference to a repository hosted
                                      elsewhere, often on GitHub.

  Clone                               Download a remote repository and
                                      its Git history to your computer.

  Push                                Send local commits to a remote
                                      repository.

  Pull                                Fetch remote changes and integrate
                                      them into your current branch.

  Fetch                               Download remote updates without
                                      integrating them into your current
                                      branch.

  Merge                               Combine changes from different
                                      branches.

  `.git`                              The hidden directory where Git
                                      stores repository data and history.
  -----------------------------------------------------------------------

## Installing Git

Git must be installed on your computer before you can use Git commands
in a terminal.

### Step 1: Download Git

Open the official Git website:

<https://git-scm.com/downloads>

Choose the installer for your operating system.

### Windows installation

1.  Open <https://git-scm.com/download/win>.
2.  Download the installer suitable for your Windows system.
3.  Run the downloaded `.exe` file.
4.  Follow the setup wizard.
5.  For a beginner, the default installation options are generally
    suitable. Read each screen and keep the recommended defaults unless
    you have a specific requirement.
6.  Complete the installation.

Git for Windows normally includes **Git Bash**, a terminal where you can
run Git commands.

### macOS installation

You can install Git using one of these methods:

-   Install Apple's Command Line Tools by opening Terminal and running:

``` bash
xcode-select --install
```

-   Or install Git using Homebrew, if Homebrew is already installed:

``` bash
brew install git
```

### Linux installation

Use the package manager for your distribution.

**Ubuntu/Debian:**

``` bash
sudo apt update
sudo apt install git
```

**Fedora:**

``` bash
sudo dnf install git
```

### Step 2: Verify the installation

Open Git Bash, Terminal, or your command prompt and run:

``` bash
git --version
```

Example output (your version may be different):

``` text
git version 2.x.x
```

If a Git version is displayed, Git is installed and available in your
terminal.

### Step 3: Configure your Git identity

Git records an author name and email address in commits. Configure them
before creating your first commit:

``` bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

Use the name and email address you want associated with your commits. If
you want your commits to be associated with your GitHub account, use an
email address added and verified in that account, or the GitHub-provided
`noreply` address.

Check your configuration:

``` bash
git config --global --list
```

The `--global` option applies the setting to your user account on that
computer. A repository-specific setting can override it.

## Creating a GitHub Account

### Step 1: Open GitHub

Visit:

<https://github.com/>

### Step 2: Sign up

1.  Click **Sign up**.
2.  Enter your email address.
3.  Create a strong password.
4.  Choose a username.
5.  Complete the verification steps shown by GitHub.
6.  Verify your email address if prompted.

### Step 3: Sign in

After registration, sign in at:

<https://github.com/login>

### Step 4: Complete your profile (optional)

You can add:

-   Profile picture
-   Name and short bio
-   Location (optional)
-   Portfolio or personal website
-   Social links

For a professional developer profile, use a clear username and add
relevant projects to your profile.

**Security note:** Never share your password, personal access token, or
private SSH key. GitHub does not accept your normal account password for
Git operations over HTTPS. Use an approved authentication method, such
as browser-based sign-in through Git Credential Manager, a personal
access token where required, or SSH authentication.

## Creating Your First GitHub Repository

A **repository** is a place where a project's files and Git history are
stored.

### Step 1: Sign in to GitHub

Open <https://github.com/> and sign in.

### Step 2: Start a new repository

1.  Click the **+** icon in the top-right corner.
2.  Select **New repository**.

### Step 3: Configure the repository

Enter the following information:

-   **Repository name:** `my-first-github-project`
-   **Description:** `My first project uploaded using Git`
-   **Visibility:**
    -   **Public:** Anyone can view the repository.
    -   **Private:** Access is limited to you and people you authorize.
-   **Add a README file:** For the workflow in this guide, leave this
    unchecked so that the new remote repository starts empty.
-   **Add `.gitignore` / license:** These can be added later. Choose
    them when you understand which template or license your project
    needs.

### Step 4: Create the repository

Click **Create repository**.

GitHub will open the new repository page. Copy its HTTPS URL. It will
look similar to:

``` text
https://github.com/YOUR-USERNAME/my-first-github-project.git
```

Replace `YOUR-USERNAME` with your actual GitHub username. Use the exact
URL displayed on your repository page.

## Preparing a Project on Your Computer

Before pushing a project, create a folder and add a file.

### Step 1: Create a project folder

For example, create a folder named:

``` text
my-first-github-project
```

Inside it, create a file named `hello.py`.

### Step 2: Add some Python code

``` python
print("Hello, GitHub!")
print("This is my first project.")
```

Your folder should look like this:

``` text
my-first-github-project/
└── hello.py
```

You can use any project or programming language. The Python file is only
an example.

### Step 3: Open a terminal in the project folder

On Windows, open the folder in File Explorer, right-click in the folder,
and choose an available terminal option, or open Git Bash and navigate
to the folder using `cd`.

Example:

``` bash
cd path/to/my-first-github-project
```

The path is an example. Replace it with the actual location of your
folder.

## Pushing Your Project to GitHub

**Push** means sending commits from your local Git repository to a
remote repository, such as GitHub.

The following steps assume: - Git is installed. - Your Git identity is
configured. - You created an empty GitHub repository. - You are
currently in your local project folder. - You copied the correct
repository URL from GitHub.

### Step 1: Initialize Git

Run:

``` bash
git init
```

This initializes a new Git repository in the current folder and creates
the hidden `.git` directory.

### Step 2: Check the repository status

``` bash
git status
```

This shows which files are untracked, modified, or staged.

### Step 3: Add files to the staging area

To stage all changes in the current directory:

``` bash
git add .
```

To stage only one file:

``` bash
git add hello.py
```

**What does `git add` do?** It selects changes to be included in the
next commit. It does not upload files to GitHub.

### Step 4: Create your first commit

``` bash
git commit -m "Initial commit"
```

A commit saves the staged changes in your local repository's history.

The text inside quotation marks is the commit message. Write a short
description of the changes.

### Step 5: Rename the current branch to `main`

``` bash
git branch -M main
```

This renames the current branch to `main`. It is commonly used when
preparing a new repository for GitHub.

### Step 6: Connect your local repository to GitHub

Run the following command, replacing the example URL with the exact
HTTPS URL copied from your GitHub repository:

``` bash
git remote add origin https://github.com/YOUR-USERNAME/my-first-github-project.git
```

Here: - `remote` manages connections to remote repositories. - `add`
creates a new remote reference. - `origin` is the conventional name for
the remote repository. - The URL identifies the GitHub repository.

Verify the connection:

``` bash
git remote -v
```

You should see the fetch and push URLs for `origin`.

### Step 7: Push your code to GitHub

``` bash
git push -u origin main
```

Meaning: - `push`: Send local commits to a remote repository. - `-u`:
Set the upstream tracking relationship for this branch. - `origin`: The
remote repository name. - `main`: The branch being pushed.

On the first push, Git may ask you to authenticate. Follow the browser
sign-in prompt if Git Credential Manager opens it. If authentication is
requested in another form, use a supported method such as a personal
access token or SSH. Do not enter your normal GitHub account password as
a Git HTTPS password.

After the push succeeds, refresh your GitHub repository page. Your files
should appear there.

### Complete command sequence

Run these commands one by one from inside your project folder. Replace
the remote URL with your own repository URL.

``` bash
git init
git status
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/my-first-github-project.git
git remote -v
git push -u origin main
```

**Important:** Do not copy the example URL unchanged. Use the URL of the
repository you created.

## Understanding the Git Workflow

A typical Git workflow has four important stages:

1.  **Working directory:** Create or edit files.
2.  **Staging area:** Select the changes using `git add`.
3.  **Local repository:** Save a checkpoint using `git commit`.
4.  **Remote repository:** Upload commits using `git push`.

``` text
Create or edit files
        |
        v
   git add .
        |
        v
   Staging Area
        |
        v
 git commit -m "message"
        |
        v
  Local Repository
        |
        v
 git push origin main
        |
        v
  GitHub Repository
```

Remember:

-   `git add` stages changes.
-   `git commit` saves staged changes locally.
-   `git push` uploads local commits to the remote repository.

These commands perform different jobs.

## Useful Git Commands

  -----------------------------------------------------------------------
  Command                             Purpose
  ----------------------------------- -----------------------------------
  `git --version`                     Check the installed Git version.

  `git config --global --list`        View global Git configuration.

  `git init`                          Initialize a repository.

  `git status`                        Check the current repository
                                      status.

  `git add .`                         Stage all changes in the current
                                      directory.

  `git add filename`                  Stage a specific file.

  `git commit -m "message"`           Commit staged changes.

  `git log`                           View commit history.

  `git log --oneline`                 View a compact commit history.

  `git diff`                          View unstaged changes.

  `git branch`                        List local branches.

  `git branch -M main`                Rename the current branch to
                                      `main`.

  `git remote -v`                     List configured remote URLs.

  `git push`                          Push commits to the configured
                                      upstream branch.

  `git pull`                          Fetch and integrate remote changes.

  `git clone URL`                     Clone a remote repository.

  `git restore filename`              Discard unstaged changes in a
                                      tracked file. Use carefully.
  -----------------------------------------------------------------------

## Common Errors and Solutions

### 1. `git is not recognized` or `command not found`

**Possible reason:** Git is not installed, or the terminal cannot find
the Git executable.

**Solution:** - Install Git from <https://git-scm.com/downloads>. -
Close and reopen the terminal. - On Windows, check that Git was added to
PATH during installation.

### 2. `Author identity unknown`

**Possible reason:** Git does not know which name and email to record in
commits.

**Solution:**

``` bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

### 3. `remote origin already exists`

**Possible reason:** A remote named `origin` is already configured.

**Check the current remote:**

``` bash
git remote -v
```

**If the URL is incorrect, update it:**

``` bash
git remote set-url origin https://github.com/YOUR-USERNAME/REPOSITORY-NAME.git
```

### 4. `src refspec main does not match any`

**Possible reason:** The local branch does not have a commit yet, or the
branch name is different.

**Solution:**

``` bash
git status
git add .
git commit -m "Initial commit"
git branch -M main
git push -u origin main
```

If there is genuinely nothing to commit, check that you created a
project file and that it is not excluded by `.gitignore`.

### 5. `Authentication failed`

**Possible reason:** The authentication method or credentials are
incorrect, expired, or missing.

**Solution:** - Complete the browser authentication prompt if Git
Credential Manager offers one. - Otherwise configure a supported HTTPS
or SSH authentication method. - For HTTPS, use a personal access token
where Git requests token-based authentication, not your normal GitHub
password. - Check that the account has permission to push to the
repository.

### 6. `rejected` or `non-fast-forward`

**Possible reason:** The remote repository contains commits that are not
present locally. This can happen if you created a README on GitHub
before pushing local work.

**Solution:**

First, inspect the situation. If you want to keep both the remote and
local work, integrate the remote changes:

``` bash
git pull --rebase origin main
```

Then push:

``` bash
git push -u origin main
```

If Git reports conflicts, resolve them in the affected files, stage the
resolved files, and continue the rebase with:

``` bash
git add .
git rebase --continue
```

Do not use force push as a first solution. It can overwrite remote
history.

### 7. `nothing to commit, working tree clean`

**Meaning:** Git does not currently detect uncommitted changes. Your
files may already be committed, or you may not have edited or created a
file.

**Check:**

``` bash
git status
git log --oneline
```

## Best Practices

1.  **Write meaningful commit messages.** Prefer
    `Add student login validation` over `changes`.
2.  **Commit regularly.** Save logical units of work instead of waiting
    until the entire project is complete.
3.  **Check status before committing.** Use `git status` to review what
    will be included.
4.  **Use a `.gitignore` file.** Exclude generated files, virtual
    environments, caches, and local configuration files that should not
    be committed.
5.  **Never upload secrets.** Do not commit passwords, API keys, access
    tokens, private keys, or database credentials.
6.  **Use a README.** Explain what the project does, how to install it,
    and how to run it.
7.  **Use branches for separate features.** Keep experimental work
    separate from the main branch.
8.  **Review changes before pushing.** Use `git diff` and `git status`.
9.  **Choose repository visibility carefully.** Public repositories can
    be viewed by anyone.
10. **Keep your GitHub profile professional.** Add useful project
    descriptions and documentation.

### Example `.gitignore` for a Python project

Create a file named `.gitignore` in the project root:

``` gitignore
# Python cache files
__pycache__/
*.py[cod]

# Virtual environments
venv/
.venv/
env/

# Environment variables and secrets
.env

# Editor settings
.vscode/

# Operating system files
.DS_Store
Thumbs.db
```

A `.gitignore` file tells Git which untracked files to ignore. It does
not automatically remove files that are already tracked.

## Practice Exercise

Create and upload a simple Python project.

### Task

1.  Create a folder named `student-management`.
2.  Inside it, create a file named `main.py`.
3.  Add the following code:

``` python
students = ["Amit", "Neha", "Rahul"]

print("Student Management System")

for student in students:
    print(student)
```

4.  Create a GitHub repository named `student-management`.
5.  Initialize Git inside your local project folder.
6.  Stage the files.
7.  Commit the changes.
8.  Connect the local repository to GitHub.
9.  Push the `main` branch.
10. Open GitHub and verify that `main.py` is visible.

### Bonus task

Make a change to `main.py`, then upload the update using:

``` bash
git status
git add .
git commit -m "Update student list"
git push
```

Because you set the upstream branch during the first push, `git push` is
normally sufficient for subsequent pushes from that branch.

## Quick Revision

  -----------------------------------------------------------------------
  Question                            Answer
  ----------------------------------- -----------------------------------
  What is Git?                        A version control system.

  What is GitHub?                     An online platform for hosting and
                                      collaborating on Git repositories.

  Which command checks the Git        `git --version`
  version?                            

  Which command initializes Git?      `git init`

  Which command checks repository     `git status`
  status?                             

  Which command stages changes?       `git add .`

  Which command creates a commit?     `git commit -m "message"`

  Which command connects a remote     `git remote add origin URL`
  repository?                         

  Which command uploads commits to    `git push`
  GitHub?                             

  Which command downloads and         `git pull`
  integrates remote changes?          

  Which command copies a remote       `git clone URL`
  repository locally?                 
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## Official Learning Resources

-   Git official website: <https://git-scm.com/>
-   Git documentation: <https://git-scm.com/doc>
-   Git download page: <https://git-scm.com/downloads>
-   GitHub: <https://github.com/>
-   GitHub Docs: <https://docs.github.com/>
-   GitHub's Git guide:
    <https://docs.github.com/en/get-started/using-git/about-git>

------------------------------------------------------------------------

**End of Guide**

You have now covered the basic workflow: install Git, create a GitHub
account, create a repository, track files, commit changes, and push your
project to GitHub.

------------------