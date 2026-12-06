# TEN-Day4-Scrum-Sprint-Backlog ? Scrum Sprint Backlog

## Title
Scrum sprint backlog and burndown report.

## Internship Assignment/Day
TEN Software Engineering Internship ? Day 4: Agile planning and sprint tracking.

## Problem Statement
A team needs a transparent record of sprint scope, daily progress, and remaining work instead of scattered status updates.

## Objectives
Prioritize a detailed product backlog; define a sprint goal and estimated sprint scope; record daily progress and scope changes; generate a burndown chart and validate source data.

## Technologies
Python 3 standard library, CSV, SVG, Markdown.

## Tools Required
Python 3.9+, Git, text editor; no third-party packages.

## Architecture
`src/sprint_report.py` validates `data/burndown.csv` and writes `docs/burndown.svg`. Product/sprint backlog and daily progress remain portable CSV/Markdown.

## Folder Structure
`data/` product backlog, sprint backlog and daily observations; `src/` report generator; `tests/` unit tests; `docs/` progress log and generated chart.

## Installation
Clone/download and use Python 3.9 or newer. No dependency installation is required.

## Execution
From the repository root run `python src/sprint_report.py`.

## Testing
Run `python -m unittest discover -s tests -v`. Coverage includes valid/sorted input, malformed and negative data, duplicate days, and SVG output. CSV sample entries are illustrative, not claims about an actual team's completed sprint.

## Screenshots/Diagrams (if applicable)
`docs/burndown.svg` is generated from CSV; `docs/daily-progress.md` explains each illustrative checkpoint. No GUI screenshot applies.

## Key Concepts
Product/sprint backlog, story points, prioritization, acceptance criteria, daily stand-up, scope change, burndown, input validation.

## Learning Outcomes
Translate requirements into sized work, track sprint changes audibly, and automate/test a planning report.
