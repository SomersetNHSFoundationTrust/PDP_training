# Band 5 Power BI

## Overview

Power BI is a powerful business intelligence and data visualisation tool that enables users to connect to a wide range of data sources, transform and model data, and create interactive reports and dashboards. By combining data analysis with engaging visualisations, Power BI helps organisations gain insights, monitor performance, and support informed decision-making.

This chapter introduces the key features and functionality required to build effective Power BI reports and dashboards. Learners will explore how to connect to common data sources, create visualisations, analyse data using filters and drill-down capabilities, and enhance reports with interactive elements. The module also covers data modelling fundamentals, report formatting, organisational branding, and the use of approved templates to ensure consistency and usability.

---

## Learning Objectives

By the end of this chapter, the learner should be able to:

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
* Have the latest version of Power BI Desktop installed.

---

## Main Content

### PBI-8 Connect to common data sources (Excel, SQL)

Connecting to common data sources is a fundamental skill in Power BI because it allows you to access, analyse, and visualise data from the systems and files used across an organisation.

Connecting to a common data source:<br>

* Provides access to business data<br>
* Supports informed decision making<br>
* Direct connections reduces manual work<br>
* Enables data refresh and automation<br>
* Combines data from multiple sources<br>
* Improves data accuracy

Power BI can connect to many sources, including:

* Excel workbooks<br>
* CSV files<br>
* SQL databases<br>

#### Connect to a SQL data source

Open the template designed for your team in Power BI Desktop. 

1. Select Get Data (from the Home ribbon) → SQL Server.<br>

![PBI_8_Connect](../../images/PBIImages/PBI_8_Connect.png)

2. Enter the server name and database name.<br>
3. Choose Import.<br>
4. Paste SQL Statement.<br>
5. Load or Transform Data, to clean the data in Power Query before loading.<br>

#### Connect to an excel data source

1. Select Get Data (from the Home ribbon) → Excel workbook.<br>
2. Navigate to, and select the excel workbook.<br>
3. In the Navigator window, select the worksheet(s) you wish to import, under Display Options.<br>
4. Select Load.<br>
5. Once loaded, the data will appear in the Data and Fields panes and is ready for reporting.<br>
6. Preview the data to confirm it is correct by selecting Table view.<br>

![PBI_8_Excel](../../images/PBIImages/PBI_8_Excel.png)

7. Transform Data to clean or modify the data in Power Query before loading. This could include changing the date format or number type, for example.
8. Select the heading of the column -> Column tools and select format.

![PBI_8_Transform](../../images/PBIImages/PBI_8_Transform.png)

9. Select Report view.

![PBI_8_Reportview](../../images/PBIImages/PBI_8_Reportview.png)

#### Refresh the data<br>

Manual refresh:<br> 

1. Home -> Refresh.<br>

![PBI_8_Refresh](../../images/PBIImages/PBI_8_Refresh.png)

2. Or, to refresh one data source, Data -> Right click, Refresh data.<br>

![PBI_8_Refresh2](../../images/PBIImages/PBI_8_Refresh2.png)

If the connection is successful, the data refreshes without errors. If there is a problem, Power BI displays an error message indicating the issue.

---

### PBI-9 Create basic tables, matrices, charts and slicers

It is important to apply consistent formatting across all visuals. Applying consistent formatting helps create reports that are professional, easy to understand, and simple for users to navigate. Consistency allows users to focus on the data rather than spending time interpreting different layouts and designs.

Consistent formatting:<br>

* Improves readability<br>
* Enhances user experience<br>
* Supports data interpretation<br>
* Creates a professional appearance<br>
* Reinforces team standards<br>
* Makes updates easier to maintain<br>
* Supports accessibility

#### Create a table <br>

A table displays detailed data in rows and columns.

Open the template designed for your team in Power BI Desktop.<br>

![PBI_9_Table](../../images/PBIImages/PBI_9_Table.png)

1. In the **Visualizations** pane, select the Table visual.<br>
2. A blank table appears on the report canvas.<br>
3. Resize and position the table as needed.<br>
4. From the Data pane, click and drag the required fields into the Columns area.<br>
5. Use the **Format** pane to adjust:<br>

![PBI_9_Format](../../images/PBIImages/PBI_9_Format.png)

* Column headings<br>
* Font style and size<br>
* Grid lines<br>
* Colours<br>
* Totals<br>

#### Create a matrix<br>

A matrix is similar to a table but allows data to be grouped and summarised.

Select the Matrix visual from the **Visualizations** pane.<br>

![PBI_9_Matrix](../../images/PBIImages/PBI_9_Matrix.png)

Drag fields into:<br>

* Rows (e.g. Specialty)<br>
* Columns (e.g. Month)<br>
* Values (e.g. Attendances)<br>
* Expand and collapse levels to analyse data using the + icon

#### Create a chart<br>

Charts help visualise trends, comparisons and patterns.

Common chart types:<br>

* Bar chart<br>
* Column chart<br>
* Line chart<br>
* Line and stacked column chart<br>

Select a chart type from the Visualizations pane.<br>

![PBI_9_Chart](../../images/PBIImages/PBI_9_Chart.png)

Drag fields into:<br>

* Axis<br>
* Legend (optional)<br>
* Values<br>
* Format titles, colours, labels and axes

|Purpose|Recommended Chart|
|-------|-----------------|
|Compare values|Bar or Column|
|Show trends|Line|
|Show proportions| Pie or Donut|
|Compare categories over time|Stacked Column|

#### Create a slicer<br>

A slicer lets users interactively filter report data.

![PBI_9_Slicer](../../images/PBIImages/PBI_9_Slicer.png)

1. Select the Slicer visual.<br>
2. Resize the slicer.
3. Position the slicer according to your team guidelines.<br>
4. Drag a field into the slicer (e.g., Region).<br>
5. Users can then select one or more values to filter all related visuals on the page.

Common slicers:<br>

* Site<br>
* Date<br>
* Specialty

Slicer options:

1. Navigate to Visualizations->Format visual->Slicer settings->Options.

![PBI_9_SlicerOptions](../../images/PBIImages/PBI_9_SlicerOptions.png)

* List<br>
* Dropdown<br>
* Between (for dates or numbers)

2. In Selection, select single or multi-select and/or show 'select all' options.

---

### PBI-10 Use simple filters and drill-down

Filters and drill-down features allow users to focus on specific data and explore it at different levels of detail.

Filters and drill down features:

* Display only the data that meets certain criteria<br>
* Supports detailed analysis<br>
* Improves decision making<br>
* Enhances user experience<br>
* Keeps reports clear and uncluttered

![PBI_10_Filters](../../images/PBIImages/PBI_10_Filters.png)

Select the filter pane to show while editing. 

![PBI_10_Filters2](../../images/PBIImages/PBI_10_Filters2.png)

### Types of filters:

There are different types of filters:

![PBI_10_Filters3](../../images/PBIImages/PBI_10_Filters3.png)

#### Visual-level filters

Filters on this visual affect only a single visual.

1. Select a visual (e.g. chart or table).
2. Open the **Filters** pane.
3. Drag a field into the Filters on this visual section.
4. Select the values you want to display.

#### Page-level filters

Filters on this page affect all visuals on the current report page.

1. Drag a field into Filters on this page.
2. Choose the required values.

#### Report-level filters

Filters on all pages affect every page in the report.

1. Drag a field into Filters on all pages.
2. Apply the required filter criteria.

Common Filter Options:

* Basic filtering (tick selected values)<br>
* Advanced filtering (greater than, contains, starts with)<br>
* Top N filtering<br>
* Relative date filtering

### Drill down

Drill down allows users to move from a high-level summary to more detailed data within a hierarchy, in the same visual. It helps users explore information interactively and identify trends, patterns, or issues without creating multiple reports.

For example, Year -> Quarter -> Month.

A hierarchy organises related fields into levels. When a hierarchy is used in a visual, Power BI enables drill down and drill up functionality.

#### Create a hierarchy manually

1. Navigate to the Data pane.

![PBI_10_Hierarchy](../../images/PBIImages/PBI_10_Hierarchy.png)

2. Right click a column.
3. Select create hierarchy.
4. A new hierarchy is created with that field as the top level.
5. Drag additional fields into the hierarchy.

For example, ICB -> PCN -> GP Practice.

Create the hierarchy manually and then use it in maps, tables, matrices, or charts to enable drill down and drill up.

#### Use Power BI's automatic date hierarchy

When you add a date field to a visual, Power BI often creates a date hierarchy.

![PBI_10_Hierarchy2](../../images/PBIImages/PBI_10_Hierarchy2.png)

You can use this immediately for drill-up and drill-down without creating anything manually.

#### Creating drill down

1. Insert a visual (for example, a bar chart, column chart, or matrix)..<br>
2. Create a hierarchy by adding multiple related fields (see above) to the same hierarchy.<br>
3. Alternatively, use a date field, as Power BI can automatically create a date hierarchy.<br>
4. Add the hierarchy to the visual's Axis, Rows, or Columns area.<br>
5. Use the drill controls in the visual header to drill up, drill down, or expand through the levels of the hierarchy.
   
#### Using drill down

![PBI_10_Drill](../../images/PBIImages/PBI_10_Drill.png)

1. Select the chart.<br>
2. Click the Drill Down button (downward arrow) in the visual header.<br>
3. Click on a data point.

The chart will move to the next level of detail.

**Go to the next level in the hierarchy**

![PBI_10_Drill2](../../images/PBIImages/PBI_10_Drill2.png)

This button **replaces** the current level with the next level in the hierarchy.

If the hierarchy is: Year -> Quarter -> Month and the chart shows 2024, 2025.<br>
Go to the next level, the year disappears and quarter appears
Q1 Q2 Q3 Q4.

**Expand all down one level in the hierarchy**

This button **keeps** the current level and **adds** the next level underneath.

![PBI_10_Drill3](../../images/PBIImages/PBI_10_Drill3.png)

When there is a visual that uses a hierarchy (for example Year → Quarter → Month or Region → PCN → Practice), this button expands every item currently shown to the next level of the hierarchy.

If the chart shows 2024, 2025

Expand all down one level would show<br>

2024 Q1<br>
2024 Q2<br>
2024 Q3<br>
2024 Q4 and so on

If selected again it would drill down to the month.

#### Using drill up

Drill up returns to a higher level.

![PBI_10_DrillUp](../../images/PBIImages/PBI_10_DrillUp.png)

Click the Drill Up arrow in the visual header.<br>
The chart moves back through the hierarchy.

|Button|Action|
|---------|-------|
|Drill Up|Moves back up one level|
|Drill Down|Lets you select a single item to drill into|
|Go to next level|Replaces the current level with the next level (e.g. Years -> Quarters)|
|Expand all down one level|Keeps the current level and adds the next level beneath|S

---

### PBI-11 Use of buttons, text, shapes or images

Buttons, text boxes, shapes, and images can improve the appearance, usability, and navigation of Power BI reports.

* Improves navigation<br>
* Provides context and guidance<br>
* Organises information<br>
* Enhances visual appeal<br>
* Highlights key information<br>

![PBI_11_TextBox](../../images/PBIImages/PBI_11_TextBox.png)

#### Text boxes

Text boxes are used to provide titles, instructions, and explanations.

1. Select Insert -> Text Box.
2. Enter the required text.

Format the text using:
* Font style and size
* Colour
* Alignment
* Background

#### Shapes

![PBI_11_Shapes](../../images/PBIImages/PBI_11_Shapes.png)

1. Select Insert -> Shapes.
2. Choose a shape such as:

* Rectangle<br>
* Line<br>
* Arrow<br>
* Circle<br>
* Resize and position the shape<br>
* Modify fill colour, border, and transparency

Common Uses:<br>

* Separate sections of a report<br>
* Highlight key information<br>
* Create visual layouts<br>
* Design custom navigation areas<br>
* Coloured rectangles as backgrounds for KPI cards
  
#### Images

Images can add branding and visual appeal.

1. Select Insert -> Image.<br>
2. Browse for an image file.<br>
3. Insert and resize the image.<br>
4. Position it appropriately on the report page.

Common Uses:<br>

* Team logos<br>
* Icons

#### Buttons

Buttons allow users to navigate reports and perform actions.

![PBI_11_Buttons](../../images/PBIImages/PBI_11_Buttons.png)

1. Select Insert -> Buttons.
2. Choose a button style:
* Blank
* Back
* Navigator
* Reset
* Information
3. Position the button on the report.
4. Enable Action in the Format pane.
5. Configure the action type, such as:
6. Page navigation
7. Bookmark navigation
8. Web URL
9. Drill-through

Common Uses: 

* Page navigation - move between report pages.
* Reset filters - return slicers and filters to their default settings using bookmarks.
* Drill-through Navigation - Take users from a summary page to a detailed view.
* Information Buttons- Display help or guidance for report users.

---

### PBI-12 Understand Basic Data Types and Relationships

#### Data types
Data types define the kind of information stored in a column. Using the correct data type helps Power BI sort, calculate, and display data correctly.

Understanding basic data types and relationships is important to:<br>

* Ensure data is interpreted correctly<br>
* Support accurate calculations<br>
* Allow data from multiple tables to be connected<br>
* Supports filtering and drill down

Common data types include:

|Data Type|Example|
|---------|-------|
|Text|Names, locations|
|Whole Number|Counts, IDs, quantities|
|Decimal Number|Measurements, percentages|
|Date/Time|Appointment / attendance times|
|True/False|Yes/No|
|Currency|Monetary amounts|

#### Relationships

Relationships connect tables using a common field, allowing data from different sources to be analysed together. 

|ID|Patient Name|   
|------|--------| 
|123456|Mr A Test|

|ID|Appointment Date|
|--------|----------|
|123456|01/01/2026|

The ID field creates a relationship between the two tables, enabling appointment dates to be reported by ID.

1. Navigate to the Model view to look at the relationship of 2 or more tables.

![PBI_12_Relationship](../../images/PBIImages/PBI_12_Relationship.png)

2. Locate a unique identifier in each table.
3. Drag the identifier column in one table to the column in the other.
4. The new relationship menu will appear.

![PBI_12_Relationship2](../../images/PBIImages/PBI_12_Relationship2.png)

4. Select the cardinality and cross-filter direction.
5. Test the model using a visualisation.

Common Relationship Types:

|Relationship Type|Description|
|---------|-------|
|One-to-Many (1:*)|Most common relationship type. One employee can have many sales records.|
|Many-to-One (*:1)|Reverse view of a one-to-many relationship.|
|One-to-One (1:1)|One record in one table matches one record in another.|
|Many-to-Many (:)|Multiple records in both tables can match.Used when both tables contain repeated values.|
---

### PBI-13 Apply simple formatting and themes

Formatting and themes play a key role in making Power BI reports professional, consistent, and easy to understand. They help users focus on the data and insights rather than being distracted by inconsistent colours, fonts, or layouts.

Formatting and themes:

* Improves readability<br>
* Creates consistency across reports<br>
* Enhances professionalism<br>
* Supports team and organisational branding<br>
* Highlights important information<br>
* Improves user experience

#### Simple formatting

Formatting allows you to customise how report elements look, making information easier to understand and more visually appealing.

![PBI_13_Format](../../images/PBIImages/PBI_13_Format.png)

Common formatting options include:

* Changing font size, style, and colours
* Adjusting titles and labels
* Formatting numbers (currency, percentages, decimals)
* Changing chart colours
* Adding borders and backgrounds
* Aligning and resizing visuals

Examples:

####  Tables and matrices

Change column header colours.<br>
Format values as currency or percentages.<br>
Adjust text size for readability.<br>

#### Charts

Add chart titles.<br>
Change data colours.<br>
Display data labels.<br>
Edit axis titles and legends.

#### Cards

Increase the size of key figures.<br>
Apply colours to highlight important metrics.<br>

#### Themes

A theme is a collection of colours and formatting settings that can be applied across an entire report to create a consistent design.

Benefits of themes include:

* Consistent branding.<br>
* Professional appearance.<br>
* Improved user experience.<br>
* Faster report development.<br>

To apply a theme:

![PBI_13_Theme](../../images/PBIImages/PBI_13_Theme.png)

1. Open the report in Power BI Desktop.
2. Select the View tab.
3. Choose a built-in theme or import a custom theme.
4. Apply the theme to update report colours and formatting automatically.
5. Standardise chart colours.
6. Format titles and axis labels.
7. Adjust font sizes for accessibility.
8. Align visuals consistently across the page.
9. Format slicers to match the organisation's style.

---

### PBI-14 Create dashboards using the template designed for the team

Team template benefits:

* Creates a consistent look and feel<br>
* Improves user experience<br>
* Users can easily recognise reports produced by the team<br>
* Navigation and interpretation become more intuitive<br>
* Users know where to find information<br>
* Similar reports are easier to compare<br>
* Less time is spent learning how to use different reports<br>
* Makes collaboration in the team easier when multiple analysts work on reports<br>
* Pre-built page layouts saves time<br>
* Handover and maintenance become simpler

Templates can be found on the Data Reporting Portal -> Tools & Resources - > Templates -> PowerBI

1. Select the relevant template and download.<br> 
2. Save to your team's shared folder. Check the destination with your line manager, if required.<br>
3. Create a dashboard.<br> 
4. Publish on the reporting portal.<br> 

* Filters should appear horizontally under the report title.<br> 
* The change log should be hidden.<br> 
* The report information should be complete.<br>
* Please refer to the Visual Vocabulary chapter in the Best Practice Guidance [https://somerset-nhs-ft-data-engineering.github.io/Best-Practice-Guidance/content/Home.html]

---

## Exercises

Ask your line manager to upload some test dashboards in a development area before starting these exercises.

### Exercise 1: Build Basic Visualisations

Your line manager has asked you to create a dashboard that includes basic visualisations such as tables, matrices, charts, and slicers.

````{dropdown} Solution    
* Connect to a SQL database.<br>
* Verify the data has loaded correctly.<br>
* Preview the available tables.<br>
* Add a slicer.<br>
* Apply simple filters.<br>
* Create a hierarchy.<br>
* Create a column chart using the hierarchy.<br>
* Enable the drill-down.<br>
* Apply a page filter.<br>
* Which visual is most effective for different analysis.
````

### Exercise 2:

A manager has asked for charts that move from a high-level summary to more detailed data within the same visual. Create some charts with drill down.

````{dropdown} Solution  
* Consider which charts would support this.<br>
* Are there visuals with date fields that have created the hierarchy automatically?
* Practice the drill down and drill up functions.
* Demo with the end users and ask for feedback.
````

### Exercise 3:

You have been asked by your line manager to create an interactive page on an existing Power BI report.

````{dropdown} Solution    
* Consider using buttons, text boxes, shapes, and images.
* Format the visuals consistently.
* Add a report title using a text box.
* Create a navigation button to other report pages.
* Add informative text explaining how to use the report in the Report Information page.
````

### Stretch Exercise

Redesign an existing Power BI report to improve the user experience.

````{dropdown} Solution    
Consider:
* Contacting the end users for feedback. Does the existing report support  their requirements?
* Using the template designed for your team.
* Improving visual layout and readability.
* Additional features or metrics, such as slicers or buttons.
* Reducing clicks required to find information.
* Including hierarchy(s).
````

## Reflection

Take a few moments to think about how the concepts in this chapter relate to your current work and development goals.

Consider the following questions:

1. How confident are you in connecting Power BI to common data sources such as Excel workbooks and SQL databases? What challenges did you encounter, and how did you resolve them?
2. How effectively can you create basic visualisations, including tables, matrices, charts, and slicers? Which visualisations best supported the analysis and presentation of the data?
3. How well did you use filters and drill-down functionality to investigate data at different levels of detail? What insights were you able to uncover through these features?
4. How successfully did you enhance your reports using buttons, text boxes, shapes, and images? Did these elements improve the user experience, navigation, and presentation of information?
5. How well do you understand data types and relationships within the Power BI data model? How did this understanding help you build accurate and reliable reports?
6. How effectively did you apply formatting options and organisational themes? In what ways did these changes improve the consistency, readability, and usability of your reports?
7. How confident are you in creating and customising dashboards using the team's approved Power BI dashboard template? What customisations did you make to meet reporting needs while maintaining standards?
8. How well did you build clear and interactive Power BI reports that support business reporting requirements? What feedback or evidence suggests that the reports meet users' needs and objectives?

## Summary

This chapter covered the key skills required to create effective reports and dashboards in Power BI. It covered connecting to data sources, building and formatting visualisations, understanding basic data modelling concepts, and designing interactive reports that support business reporting needs.

You should now be able to:

* Connect Power BI to common data sources and prepare data for reporting.
* Create effective visualisations and dashboards to analyse, present, and communicate information.
* Use filters, slicers, and drill-down functionality to explore data at different levels of detail.
* Enhance reports with interactive and visual elements to improve the user experience.
* Understand the fundamentals of data modelling, including data types and relationships.
* Apply consistent formatting, themes, and templates to create professional reports.
* Build and customise dashboards using approved team standards and templates.
* Develop engaging, interactive, and business-focused Power BI reports and dashboards.

