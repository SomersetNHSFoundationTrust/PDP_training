# Contributing to the PDP Training Jupyter Book

Thank you for helping to improve the PDP Training Jupyter Book.

This Jupyter Book provides practical training materials to support the professional development of Data Analysts and Data Scientists. Contributions from subject matter experts, trainers, analysts, scientists, and other data professionals are welcome.

## Contents

- guiding-principles
- types-of-contribution
- learning-areas
- before-you-start
- content-standards
- chapter-structure
- notebook-standards
- code-standards
- data-and-information-governance
- accessibility
- making-a-contribution
- pull-request-checklist
- review-process
- reporting-issues

## Guiding Principles

Contributions should be:

- Accurate and evidence based
- Practical and relevant to the workplace
- Clear and accessible
- Reproducible where applicable
- Inclusive and suitable for different levels of experience
- Aligned with Personal Development Plan objectives
- Appropriate for Data Analysts and Data Scientists
- Maintainable by future contributors

Where possible, content should help learners apply their knowledge rather than only describe concepts.

## Types of Contribution

We welcome several types of contribution.

### New Learning Content

Examples include:

- SQL tutorials and exercises
- Python tutorials and notebooks
- Power BI guidance
- Statistical methods
- Worked examples
- Case studies
- Assessment questions
- Reflection activities

### Improvements to Existing Content

Examples include:

- Correcting technical errors
- Clarifying explanations
- Fixing spelling or grammar
- Updating screenshots
- Replacing broken links
- Improving exercises
- Adding missing references
- Improving accessibility

### Technical Improvements

Examples include:

- Updating the Jupyter Book configuration
- Improving navigation
- Adding automated checks
- Improving the build process
- Updating package dependencies
- Resolving warnings and build failures

## Learning Areas

Content should normally contribute to a learning area contained within the PDPs, for example:

### SQL

SQL content may cover:

- SQL fundamentals
- Query structure
- Filtering and sorting
- Joins and unions
- Aggregations
- Subqueries
- Common Table Expressions
- Window functions
- Stored procedures
- Query optimisation
- Relational database concepts

### Python

Python content may cover:

- Python fundamentals
- Data types and data structures
- Functions and classes
- File handling
- Pandas
- NumPy
- Data visualisation
- Jupyter notebooks
- APIs and data access
- Testing
- Git and GitHub
- Reproducible analysis

### Power BI

Power BI content may cover:

- Power Query
- Data modelling
- Relationships
- DAX
- Measures
- Calculated columns
- Report development
- Dashboard design
- Data visualisation
- Publishing and sharing
- Data refresh
- Performance optimisation

Use `Power BI` in prose. The abbreviation `pbi` may be used in folder and file names where shorter names are helpful.

### Statistics

Statistics content may cover:

- Descriptive statistics
- Probability
- Sampling
- Statistical distributions
- Confidence intervals
- Hypothesis testing
- Correlation
- Regression
- Time series analysis
- Model evaluation
- Statistical communication

## Before You Start

Before creating new material:

1. Review the existing contents of the book.
2. Check whether similar material already exists.
3. Identify the relevant learning area.
4. Define the intended audience and level.
5. Confirm the proposed learning objectives.
6. Consider whether the material should be a Markdown chapter, notebook, exercise, or case study.

For substantial additions, raise an issue or discuss the proposal with a repository maintainer before beginning work.

## Content Standards

### Writing Style

Use:

- Plain English
- Short paragraphs
- Clear headings
- Active voice
- Consistent terminology
- Relevant examples
- Explanations of technical terms

Avoid:

- Unexplained acronyms
- Unnecessary jargon
- Very long paragraphs
- Assumptions about prior knowledge
- References to local systems without sufficient context
- Language that excludes or stereotypes groups of people

### Titles and Headings

Use a single level-one heading for the chapter title:

```markdown
# Introduction to SQL Joins
```

Use level-two and level-three headings to organise content:

```markdown
## Learning Objectives

### Inner Joins
```

Do not skip heading levels. Please include codes that relate to codes within the PDP.

### Links

Use descriptive link text.

Preferred:

```markdown
Read the link-to-documentation for more information.
```

Avoid:

```markdown
link-to-documentation.
```

Check that external and internal links work before submitting a contribution.

### Images

Store images in the appropriate `images` or `assets` folder.

Use:

- Descriptive file names
- Relative file paths
- Alternative text
- Captions where additional context is required

Example:

```markdown
../images/power-bi-monthly-activity.png
```

Do not include sensitive, personal, confidential, or patient-identifiable information in screenshots.

### References

Provide references for:

- Definitions
- Statistical methods
- External standards
- Published research
- Material adapted from other sources

Do not copy content unless its licence permits reuse. Clearly attribute adapted material.

## Chapter Structure

New chapters should normally use the following structure:

```markdown
# Chapter Title

## Overview

Briefly explain what the chapter covers and why it is relevant.

## Learning Objectives

By the end of this chapter, the learner should be able to:

- Describe...
- Explain...
- Apply...
- Evaluate...

## Prerequisites

List any knowledge, software, or previous chapters required.

## Main Content

Present the learning material using clear headings, examples, and explanations.

## Worked Example

Show how the technique can be applied.

## Exercise

Provide an opportunity for the learner to practise.

## Reflection

Include prompts that help the learner relate the material to their role and PDP objectives.

## Summary

Summarise the main learning points.

## Further Reading

Provide relevant documentation, guidance, or references.
```

Sections may be adapted where they do not suit the subject, but every chapter should have clear learning objectives.

## Notebook Standards

Jupyter notebooks should:

- Run successfully from beginning to end
- Include explanatory Markdown cells
- State the learning objectives
- Explain important code
- Use meaningful variable names
- Avoid unnecessary outputs
- Use relative file paths
- Include instructions for required packages
- Include a summary or conclusion
- Be cleared of sensitive information

Notebooks should not depend on code that has been run out of order.

Before submitting a notebook:

1. Restart the kernel.
2. Run all cells.
3. Check that the outputs are correct.
4. Confirm that no errors or warnings require attention.
5. Build the Jupyter Book locally.

## Code Standards

### Python

Python contributions should follow PEP 8 where practical.

Use:

- Meaningful variable and function names
- Functions for reusable logic
- Docstrings
- Type hints where they improve clarity
- Comments that explain why something is done

Example:

```python
def calculate_mean(values: list[float]) -> float:
    """Return the arithmetic mean of a non-empty list.

    Args:
        values: A list of values.

    Returns:
        The mean of the list.
    """
    return sum(values) / len(values)
```

Avoid including credentials, access tokens, connection strings, or passwords in code.

### SQL

SQL examples should:

- Use consistent indentation
- Use meaningful table and column aliases
- Explain the intended result
- Avoid destructive operations unless essential
- Use fictional or appropriately anonymised data

Example:

```sql
SELECT
    service_name,
    COUNT(*) AS activity_count
FROM activity
GROUP BY
    service_name
ORDER BY
    activity_count DESC;
```

Where SQL dialects differ, state which dialect the example uses.

### Power BI

Power BI contributions should:

- Explain the purpose of each transformation or calculation
- Clearly distinguish measures from calculated columns
- Use meaningful measure and field names
- Explain the expected filter context
- Include accessible visualisation guidance
- Avoid screenshots containing sensitive information

DAX examples should be formatted consistently:

```DAX
Total Activity =
SUM(Activity[ActivityCount])
```

### Statistics

Statistical content should:

- State the assumptions of each method
- Explain when a method is appropriate
- Describe important limitations
- Distinguish statistical significance from practical importance
- Avoid overstating conclusions
- Explain results in language suitable for the intended audience

Where possible, include both a technical interpretation and a plain-English interpretation.

## Data and Information Governance

Training materials must not contain:

- Patient-identifiable information
- Personal data
- Confidential operational information
- Credentials or access tokens
- Production connection strings
- Sensitive screenshots
- Restricted datasets

Use synthetic, anonymised, or approved open data for examples.

Synthetic data must be clearly labelled as synthetic. Contributors are responsible for confirming that data and materials are suitable for inclusion before submitting them.

## Accessibility

Contributions should be accessible to as many learners as possible.

Please ensure:

- Headings follow a logical structure
- Images have meaningful alternative text
- Charts have clear titles and labels
- Colour is not the only way information is communicated
- Tables have clear headings
- Link text is descriptive
- Language is clear and concise
- Code examples are explained in the surrounding text
- Videos or audio include suitable alternatives where possible

## Making a Contribution

### 1. Create a Branch

Create a branch with a short, descriptive name:

```bash
git checkout -b feature/sql-window-functions
```

Other examples include:

```text
feature/python-pandas-introduction
feature/power-bi-data-modelling
feature/statistics-confidence-intervals
fix/broken-navigation-link
docs/improve-contributing-guide
```

### 2. Make Your Changes

Add or update the relevant files.

Ensure that new chapters are added to `_toc.yml` if they should appear in the published book.

### 3. Build the Book

Build the book locally:

```bash
jupyter-book build .
```

Review the build output and resolve warnings caused by your changes.

### 4. Review the Output

Open the generated HTML and check:

- Navigation
- Page layout
- Images
- Code formatting
- Equations
- Links
- Exercises
- Notebook outputs

The generated HTML will normally be available from:

```text
_build/html/index.html
```

### 5. Commit Your Changes

Stage and commit your changes using a clear commit message:

```bash
git add .
git commit -m "Add introduction to SQL window functions"
```

### 6. Push Your Branch

Push the branch to GitHub:

```bash
git push origin feature/sql-window-functions
```

### 7. Create a Pull Request

The pull request description should explain:

- What has changed
- Why the change is needed
- Which learning area it supports
- Who the intended audience is
- How the contribution was tested
- Whether any follow-up work is required

## Pull Request Checklist

Before submitting a pull request, confirm that:

- [ ] The content has clear learning objectives.
- [ ] The intended audience and level are clear.
- [ ] Technical content is accurate.
- [ ] Markdown renders correctly.
- [ ] Notebooks run from beginning to end.
- [ ] The Jupyter Book builds successfully.
- [ ] New pages have been added to `_toc.yml`.
- [ ] Images use relative paths.
- [ ] Images include suitable alternative text.
- [ ] Links have been checked.
- [ ] Spelling and grammar have been reviewed.
- [ ] Examples do not contain sensitive information.
- [ ] Data is synthetic, anonymised, open, or approved.
- [ ] Sources and adapted materials are attributed.
- [ ] The contribution supports an identified PDP learning area.

## Review Process

Pull requests will normally be reviewed for:

- Technical accuracy
- Clarity
- Educational value
- Accessibility
- Reproducibility
- Data governance
- Consistency with existing content
- Long-term maintainability

Reviewers may suggest changes before approving a contribution.

Feedback should be constructive, specific, and focused on improving the learning resource.

## Reporting Issues

Use the repository issue tracker to report:

- Technical errors
- Broken links
- Build failures
- Unclear explanations
- Missing content
- Accessibility problems
- Suggested improvements

When reporting an issue, include:

- The affected chapter or file
- A description of the problem
- The expected behaviour or content
- Screenshots or error messages, where appropriate
- A suggested solution, if available

## Thank You

Thank you for contributing your knowledge and experience.

Every contribution helps make the PDP training materials more useful, practical, and accessible for Data Analysts and Data Scientists.