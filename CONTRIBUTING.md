# Contributing to Little Library

Thank you for helping! Every kind of fix is welcome: code bugs, wrong documentation,
typos, and missing tests.

## 1. Pick something to work on

- Find a problem by using the app, reading the docs and comparing them with the code,
  or by looking at the open issues.
- Before you start, check that nobody else is already working on it. If an issue exists,
  comment "I'll take this" on it. If none exists, open one using the issue template.
- Choose one problem per pull request. Small pull requests get reviewed faster.

## 2. Set up

1. Fork the repository and clone your fork.
2. Add the original repository as `upstream`:
   `git remote add upstream <original-repo-url>`
3. Follow the Installation steps in the [README](README.md) and check that the app runs.

## 3. Make your change

1. Update from upstream: `git fetch upstream` then
   `git switch -c yourname/short-description upstream/main`
2. Make the smallest change that fixes the problem. Do not reformat or rename unrelated code.
3. Fix the **cause** of the problem, not just the symptom.
4. Run the app and try the feature you changed. Note the exact steps you used, because you will describe them in your pull request.
5. Add or update a test. If a test for your bug is marked `xfail`, remove the marker.
6. Run `pytest` and `flake8 app tests run.py`. Both must pass.

## 4. Commit

Write a short message in the imperative mood, such as `Fix search to ignore case`
or `Correct port number in README`. Mention the issue number if there is one
(for example `Fixes #12`).

## 5. Open a pull request

1. Push your branch to your fork: `git push -u origin yourname/short-description`
2. Open a pull request against the `main` branch of the original repository.
3. Fill in the template: what was wrong, how you fixed it, and how you checked it.

## Documentation changes

Check every claim against the code or the running app before you change it. If the code and
the docs disagree and you cannot tell which is right, say so in your pull request or issue
and ask the maintainers.

## After you open a pull request

A maintainer will review it. They may ask questions or request changes. Reply politely,
push new commits to the same branch, and be patient. Reviewers are volunteers.

## Be kind

Be respectful and assume good intentions, whether you are the author or the reviewer.
