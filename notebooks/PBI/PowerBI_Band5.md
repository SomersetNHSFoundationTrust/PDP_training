# Band 5 Power BI

## Overview

Power BI is Microsoft's business intelligence and data visualisation platform that helps organisations turn raw data into meaningful insights. It allows users to connect to data from multiple sources, analyse information, and create interactive reports and dashboards that support better decision-making.

---

## Learning Objectives

By the end of this chapter, the learner shold be able to:

* Connect Power BI to common data sources, including Excel workbooks and SQL databases.
* Create basic visualisations such as tables, matrices, charts, and slicers to present and analyse data.
* Apply simple filters and use drill-down functionality to explore data at different levels of detail.
* Enhance reports through the use of buttons, text boxes, shapes, and images to improve navigation and presentation.
* Understand and apply basic data types and relationships within the Power BI data model.
* Format reports using simple visual formatting options and organisational themes to improve consistency and usability.
* Create and customise dashboards using the team's approved Power BI dashboard template.
* Build clear and interactive Power BI reports that support business reporting requirements.

---

## Prerequisites

* Understand basic computer file navigation.
* Complete the Band 4 Power BI chapter.
* Have the latest version of Power BI Desktop installed (also covered below).

---

## Main Content

### PBI-8 Connect to common data sources (Excel, SQL)

Launch **Power BI desktop** and select **Get Data** from the Home ribbon.

**Choose a Data Source:**

Power BI can connect to many sources, the most commonly used:

Excel<br>
CSV/Text files<br>
SQL Server<br>

**Connect to the Source**

Click Get Data → SQL Server.<br>
Enter the server name and database name (if known).<br>
Choose Import.<br>
Paste SQL Statement.<br>
Load or Transform Data, to clean the data in Power Query before loading.<br>

**Refresh the Data**<br>

Manual refresh:<br> 
Home -> Refresh, or to refresh one data source<br>
Data -> Right click, Refresh data<br>

If the connection is successful, the data refreshes without errors. If there is a problem, Power BI displays an error message indicating the issue.

![PBI_8_Connect](../PBIImages/PBI_8_Connect.png)

---

### PBI-9 Create basic tables, matrices, charts and slicers

Apply consistent formatting across all visuals.

**Create a table**
A table displays detailed data in rows and columns.

Open the template designed for your team in Power BI Desktop.
In the Visualizations pane, select the Table visual
A blank table appears on the report canvas.
From the Fields pane, drag the required fields into the Values area.
Resize and position the table as needed.

Use the Format pane to adjust:
Column headings
Font size
Grid lines
Colours

**Create a Matrix**
A matrix is similar to a table but allows data to be grouped and summarised.

Select the Matrix visual from the Visualizations pane.
Drag fields into:
Rows (e.g., Specialty)
Columns (e.g., Month)
Values (e.g., Attendances)
Expand and collapse levels to analyse data.

**Create a Chart**
Charts help visualise trends, comparisons and patterns.

Common chart types:
Bar Chart
Line Chart
Pie Chart

Other chart types can be found in the Graph Library [https://somerset-nhs-ft-data-engineering.github.io/Best-Practice-Guidance/content/Home.html]

Select a chart type from the Visualizations pane.
Drag fields into:
Axis
Legend (optional)
Values
Format titles, colours, labels and axes.

|Purpose|Recommended Chart|
|-------|-----------------|
|Compare values|Bar or Column|
|Show trends|Line|
|Show proportions| Pie or Donut|
|Compare categories over time|Stacked Column|

**Create a Slicer**
A slicer lets users interactively filter report data.

Select the Slicer visual.
Drag a field into the slicer (e.g., Region).
Users can then select one or more values to filter all related visuals on the page.

Common slicers:
Site
Date
Specialty

Slicer options:

Visualizations->Format visual->Slicer settings->Options

List
Dropdown
Between (for dates or numbers)

Visualizations->Format visual->Slicer settings->Options

Selet single or multi-select and/or show "select all" options

Guidance notes can be found under Visual Vocabulary in the Best Practice Guidance [https://somerset-nhs-ft-data-engineering.github.io/Best-Practice-Guidance/content/Home.html]

---

### PBI-10 Use simple filters and drill-down.

Filters and drill-down features allow users to focus on specific data and explore it at different levels of detail.

Use Simple Filters

Filters help you display only the data that meets certain criteria.

### Types of Filters:

* Visual-Level Filters

Affect only a single visual.

Select a visual (e.g. chart or table).
Open the **Filters** pane.
Drag a field into the Filters on this visual section.
Select the values you want to display.

* Page-Level Filters

Affect all visuals on the current report page.

Drag a field into Filters on this page.
Choose the required values.

* Report-Level Filters

Affect every page in the report.

Drag a field into Filters on all pages.
Apply the required filter criteria.

* Common Filter Options

Basic filtering (tick selected values)
Advanced filtering (greater than, contains, starts with)
Top N filtering
Relative date filtering 

### Drill Down

Drill down allows users to move from a high-level summary to more detailed data within a hierarchy.

For example Year-> Quarter-> Month

* Creating Drill Down

Insert a chart (e.g. Column Chart).
Add multiple fields to the Axis area to create a hierarchy.
Year
Quarter
Month
Power BI automatically creates the hierarchy.

* Using Drill Down

Select the chart.
Click the Drill Down button (downward arrow) in the visual header.
Click on a data point.

The chart will move to the next level of detail.

* Using Drill Up

To return to a higher level:

Click the Drill Up arrow in the visual header.
The chart moves back through the hierarchy.

---

### PBI-11 Use of buttons, text, shapes or images.

Buttons, text boxes, shapes, and images can improve the appearance, usability, and navigation of Power BI reports.

* Text Boxes

Text boxes are used to provide titles, instructions, and explanations.

Select Insert > Text Box.
Enter the required text.

Format the text using:
Font style and size
Colour
Alignment
Background

* Shapes

Select Insert > Shapes.
Choose a shape such as:
Rectangle
Line
Arrow
Circle
Resize and position the shape.
Modify fill colour, border, and transparency.

*Common Uses:<br>
Separate sections of a report<br>
Highlight key information<br>
Create visual layouts<br>
Design custom navigation areas*<br>

Example:
 Use coloured rectangles as backgrounds for KPI cards.

 * Images

Images can add branding and visual appeal.

Select Insert > Image.
Browse for an image file.
Insert and resize the image.
Position it appropriately on the report page.

*Common Uses:<br>
Team logos
Icons*

* Buttons

Buttons allow users to navigate reports and perform actions.

Select Insert > Buttons.
Choose a button style:
Blank
Back
Navigator
Reset
Information
Position the button on the report.
Enable Action in the Format pane.
Configure the action type, such as:
Page navigation
Bookmark navigation
Web URL
Drill-through

*Common Uses
Page navigation - move between report pages
Reset filters - return slicers and filters to their default settings using bookmarks
Drill-through Navigation - Take users from a summary page to a detailed view.
Information Buttons- Display help or guidance for report users

---

### PBI_15 Understand Basic Data Types and Relationships

Data types define the kind of information stored in a column. Using the correct data type helps Power BI sort, calculate, and display data correctly.

Common data types include:

|Data Type|Example|
|---------|-------|
|Text|Names, locations|
|Whole Number|Counts, IDs, quantities|
|Decimal Number|Measurements, percentages|
|Date/Time|Appointment / attendance times|
|True/False|Yes/No|
|Currency|Monetary amounts|

Relationships connect tables using a common field, allowing data from different sources to be analysed together. 

|ID|Patient Name|   
|--------|------------| 
|123456|Mr A Test|

|ID|Appointment Date|
|--------|----------------|
|123456|01/01/2026|

The ID field creates a relationship between the two tables, enabling appointment dates to be reported by ID.

* Common Relationship Types
  
One-to-Many (1:*)

Most common relationship type.
One employee can have many sales records.

Many-to-One (*:1)

Reverse view of a one-to-many relationship.

One-to-One (1:1)

One record in one table matches one record in another.

Many-to-Many (:)

Multiple records in both tables can match.
Used when both tables contain repeated values.

---

### PBI_13 Apply simple formatting and themes

* Simple Formatting

Formatting allows you to customise how report elements look, making information easier to understand and more visually appealing.

Common formatting options include:

Changing font size, style, and colour.
Adjusting titles and labels.
Formatting numbers (currency, percentages, decimals).
Changing chart colours.
Adding borders and backgrounds.
Aligning and resizing visuals.

Examples

Tables and Matrices

Change column header colours.
Format values as currency or percentages.
Adjust text size for readability.

Charts

Add chart titles.
Change data colours.
Display data labels.
Edit axis titles and legends.

Cards

Increase the size of key figures.
Apply colours to highlight important metrics.

Guidance notes can be found under Visual Vocabulary in the Best Practice Guidance [https://somerset-nhs-ft-data-engineering.github.io/Best-Practice-Guidance/content/Home.html]

* Themes

A theme is a collection of colours and formatting settings that can be applied across an entire report to create a consistent design.

Benefits of themes include:

Consistent branding.
Professional appearance.
Improved user experience.
Faster report development.

To apply a theme:

Open the report in Power BI Desktop.
Select the View tab.
Choose a built-in theme or import a custom theme.
Apply the theme to update report colours and formatting automatically.

---

### PBI_14 Create dashboards using the template designed for the team

Templates can be found on the Data Reporting Portal -> Tools & Applications - > Templates -> PowerBI

Select the relevant template and download. Save to your team's shared folder. Confirm the destination with your line manager, if required.

The filters should appear under the report title
The change log should be hidden

---

### PBI_15 Advise if Power BI dashboard is appropriate to use

Power BI dashboards is a good choice when users need to explore, interact with and monitor data. For example:

Operational performance monitoring
KPIs
Exploring trends 
SPC monitoring
Interactive visuals
Filtering, slicing and drilling down into data 
Real time/near real time metrics

If the visuals are static, tables, require printing or a scheduled delivery is needed, SSRS/paginated reports may be a better solution.
