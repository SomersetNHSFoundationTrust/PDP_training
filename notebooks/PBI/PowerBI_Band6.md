# Band 6 Power BI

## Overview

Microsoft Power BI is a business intelligence and data visualisation platform used to turn data into interactive reports, dashboards and analytical insights. 

In this chapter, the learner will understand how to create an effective Power BI solution choosing the right reporting tool, building the model, create calculations, control access and design a report that helps users interpret and explore information.

---

## Learning Objectives

By the end of this chapter, the learner should be able to:
* Advise if Power BI is most appropriate tool to use.
* Create and apply DAX (Data Analysis Expressions) measures and calculated columns using functions such as SUM and CALCULATE.
* Build and manage groups and hierarchies to improve data analysis and report usability.
* Implement Row-Level Security to restrict data access based on user roles. 
* Use bookmarks and drill-through features to create interactive and dynamic reporting experiences.
* Develop KPI's (Key Performance Indicators) to present key business metrics.

---

## Prerequisites

* Have the latest version of PBI installed.
* Navigate the PBI interface and PBI server.
* Connect to and import data.
* Basic understanding of excel formulas and functions (this will support learning DAX calculations).

---

## Main Content

### PBI-15 Advise if Power BI is most appropriate tool to use.
As covered in a previous section (PBI-5 Describe when a Power BI dashboard is appropriate to use), Power BI dashboards are a good choice when users need to explore, interact with and monitor data.

Examples of considerations to make when advising whether Power BI is the most suitable tool for the reporting requirement are:
* Does the report output require visualisations (including KPI's, interactive visuals, trends) or row level data?<br>
  Power BI can show both, however creating a report in SSRS (SQL Server Reporting Services) report builder may be a better solution for row level data.
* Does data need to be exported?<br>
  Power BI and SSRS reports can both export data.
* Does the report need to contain filters and drill down function?<br>
  Power BI may be the most suitable tool for this as there are a variety of filter options and interactions that can be created within the reports. 
* Is this a one-off report for a project or will it need to be regularly updated?<br>
  Power BI reports can be automatically updated at chosen intervals on the server, however if this is a one-off project, providing the information in a spreadsheet, PowerPoint presentation or HTML file may be more suitable.
* Is the data available in the data warehouse or from a spreadsheet?<br>
  Power BI can connect to the warehouse and spreadsheets directly; however automatic updates are not available if the feed is from a spreadsheet.
* Does the report require data science techniques?<br>
  For forecasting, machine learning, simulation modelling etc, this may be more appropriate to complete using python within Jupyter notebook or Plotly (if a regular report).
* Does the report need to be restricted?<br>
  Most reporting tools can restrict user access, this includes Power BI, SSRS, Plotly apps.
* What is the desired format of the report output? Will it be circulated with other reports?<br>
  It may be that the information can be easily outputted as slides/pdf.
---

### PBI-16 Create measures and calculated columns using DAX i.e. Sum, Calculate. 

A calculated column is calculated row by row and creates a new column which is also visible in the table view of your data in PBI desktop.

A calculated measure is calculated at summary level, often for aggregate calculations like sums and percentages.

Both of these are created using DAX formula. Formula or expressions can be calculated using a variety of functions, operators, and constants.

#### Column
1. In PBI desktop, navigate to the 'Data' pane where your data connections are.
2. Click on the ellipsis next to the data set, 'New column'.
3. A formula bar will now appear at the top of the dashboard; this is where the DAX calculation is entered.
4. The screenshot below shows an 'if' formula, similar to the excel formula. This will create a new column flagging those records with activity '<=10' or '>=10'.<br>
![PBI_16_create_column](../../images/PBIImages/PBI_16_create_column.png) <br>
This example will create a new column in the dataset, where the column value will either show as a text string of ">10" if the [activity] column in Table1 is greater than 10. Otherwise, it will show the text string "<=10".

#### Measure
1. Click on the ellipsis next to the data set, 'New measure'.
2. A formula bar will appear at the top of the dashboard; this is where the DAX calculation is entered.
3. The screenshot below shows a 'calculate' formula, this will count the values in the specified column where it meets the condition(s) in the formula. In this case it will count the 'activity' column where the 'Activity_volume' column is flagged as '>10'. <br>
![PBI_16_create_measure](../../images/PBIImages/PBI_16_create_measure.png)<br>
This example will create a new measure in the dataset where the data will be aggregated by 'count' on the condition that the text string in [Activity_volume] column in Table 1 = ">10". When used in a visualisation, this measure will count the number of records where the column value = ">10". 
---

### PBI-17 Create groups and hierarchies.  

Groups can be created to combine data items within a chosen field. 

A hierarchy is a way of organising fields in a structure often ranging from a broader view to something more detailed.

#### Groups
1. Click on the ellipsis next to the field name you want to create group from, select 'New group'.
2. A window will now appear:<br>
![PBI_17_create_group](../../images/PBIImages/PBI_17_create_group.png)
3. Rename the group.
4. The only 'Group type' available is a list as this is a text field.
  To create a group on date fields, these can either be created by using a 'Group type' of list or a bin, where you can specify the size. 
5. Select the contents of the groups (use 'Ctrl' to select more than one at a time).
6. Select 'group'.<br>
![PBI_17_create_group_2](../../images/PBIImages/PBI_17_create_group_2.png)
7. To add to the group, select the new group, 'Ctrl' and select the value you want to add to the group and select 'Group'.
8. To create a group for any remaining values you want to show as 'Other', tick the 'Include Other group'.
9. Click 'Ok' and the new grouped field will be displayed in the dataset.

#### Hierarchies
1. Click on the ellipsis next to the field that will be the highest level of the hierarchy when created, select 'Create hierarchy'.
2. The hierarchy will now show in the field list.<br>
![PBI_17_create_hierarchy](../../images/PBIImages/PBI_17_create_hierarchy.png)
3. To add the next layer to the hierarchy, click on the ellipsis next to the field to be added and select 'Add to hierarchy' and select the name of the hierarchy to add it to.<br>
![PBI_17_create_hierarchy_2](../../images/PBIImages/PBI_17_create_hierarchy_2.png)
4. This will now show as another level in the hierarchy.
5. When used in a visual, there will automatically be the option to drill down to view the next level of the hierarchy.

---

### PBI-18 Implement row level security. 
Row level security restricts data access for specific users at the row level by using DAX filter expressions within roles. This means the user of the report can only access the data that has been filtered for them to view. This could be to restrict information access or to make it easier to navigate the report, for example a service manager may only want to see the activity relating to their department. 

1. Navigate to 'Modelling' in the ribbon at the top of the screen, then select 'Manage Roles'.
2. Add a '+ New' role.
![PBI_18_row_level_security](../../images/PBIImages/PBI_18_row_level_security.png)
3. Rename this to the restriction that is to be created. e.g. 'Surgery'.
4. Select the table this applies to.
5. Use the filter options to specify the rule for the restriction.
6. In this case the restriction is to filter for 'Surgery', so that when this rule is assigned to the user, they will only see the data relating to 'Surgery'.
7. There is the option to 'Switch to DAX Editor' to view the criteria written as DAX code. <br>
8. Save and close the window. <br>
9. To test this has worked, navigate to 'Modelling' in the ribbon at the top of the screen, then select 'View as', select the user (in this case 'Surgery'), the data within the report will now be restricted to the criteria that was specified for that role.
10. A red alert banner will let you know that you are viewing this report in a certain role, click 'Stop viewing' to return the workbook to normal.
11. This role now needs to be applied to user accounts once published on the PBI server.
12. Navigate to the published report on the server, click on the ellipsis next to the report name.
13. Select 'Manage', and 'Row-level security'.
14. Click '+ Add member' type the name of the group or user and then select their role e.g. in this case 'Surgery'.
15. Select 'Ok'.
16. The permissions are now set.
---

### PBI-19 Use bookmarks and drill-through. 

#### Bookmarks
A bookmark presents the report as a snapshot made at a point in time. This could be a snapshot with certain filters applied, allowing the users to navigate to this state in a single click. It could also include display properties, such as which charts to show/hide or put a spotlight on.

1. Navigate to 'View' in the ribbon at the top of the screen, then select 'Bookmarks'.
2. Set the filters on the dashboard to show the desired options for the bookmarked page. e.g. Service could be set to 'Surgery'.
3. In the bookmarks pane, select 'Add', a new bookmark will appear, rename this appropriately.
4. Click on the ellipsis next to the bookmark and click 'Update'.<br>
![PBI_19_bookmark](../../images/PBIImages/PBI_19_bookmark.png)
6. The bookmark is now set to show that current state.
7. The bookmark now needs to be added to a button to allow the user to access the bookmark.
8. Navigate to 'Insert' in the ribbon at the top of the screen, then select 'Buttons' and select one of the options.
9. This will now appear on the dashboard, click on it and a 'Format button' pane will appear.
10. Go to 'Action', select 'Type' of 'Bookmark', then choose the bookmark you have created in the following dropdown.
![PBI_19_bookmark_2](../../images/PBIImages/PBI_19_bookmark_2.png)
12. Other formatting options are available to add text and to change the style of the button.
13. Test this has worked by resetting filters on the dashboard and then clicking on the bookmark button, this should then apply the filters as per the state you set in the bookmark earlier.
14. Other buttons can be added for function such as 'Clear all slicers' which can be useful to have alongside bookmarks, to allow the user to reset the dashboard back to the original view.

Bookmarks can also be used to show/hide certain visuals. This can be useful if needing to layer visuals on top of one another and revealing each separately using a bookmarked button.
1. Navigate to 'View' in the ribbon at the top of the screen, then select 'Selection'.
2. The selection pane will show the visuals within the workbook, with options to show/hide the visual.<br>
![PBI_19_selection_pane](../../images/PBIImages/PBI_19_selection_pane.png)
4. As above, create a new bookmark.
5. Once created, hide the visuals as required in the selection pane and click 'Update' on the bookmark in the bookmark pane.
6. Then unhide the hidden visuals to reset the dashboard.
7. Create a button for this and assign the new bookmark, as above, and test it works.

#### Drill through
This allows the user to drill though a summary to reveal more detailed information on a separate page which has been prefiltered accordingly. 

Drill through from a visualisation:
1. Create a new page in the report and name appropriately, in the 'Visualizations' pane, go to the drill down options and drag in the field that will be the filter for the drilldown. e.g. Service. <br>
  Note: This field has to be one that exists in the original visual that the user will be applying the drill down function to.
2. The page is now recognised as a drill though page and a back button will automatically appear in the dashboard, to allow the user to return to the previous page.
3. In this page, create the visualisations for the drill down, this could be a table containing further detail. <br>
  Note: It doesn't have to contain the drill down field in this table/visual.
4. Go back to the main page of the report, right click on a datapoint within a visual and select 'Drillthrough' and select the drill though page to view.<br>
![PBI_19_drillthrough](../../images/PBIImages/PBI_19_drillthrough.png)

Drill through from a button:
1. A new page containing the detail needs to be set up in the same way as above.
2. Return to the main page, navigate to the 'Insert' tab in the ribbon at the top of the screen and click 'Button' and select the button type required.
3. This will now appear on the dashboard, click on it and a 'Format button' pane will appear.
4. Go to 'Action', select 'Type' of 'Drillthrough', the 'Destination' will be the page name of the drillthrough page.
5. The user will then need to select a data point on a chart, and then click the drill though button. This is an alternative option to right clicking on the data point.

---

### PBI-20 Create KPI indicators. 
KPI's can be used to show progress toward a goal or target that is being measured.

1. In the visualizations pane, select the KPI visual.<br>
![PBI_20_kpi_icon](../../images/PBIImages/PBI_20_kpi_icon.png)<br>
2. This will now appear on the dashboard.
3. Drop the required fields into:<br>
  Values: what is being measured<br>
  Trend: date or time field<br>
  Target: KPI target<br>
4. There are various options in the format options of the visual: <br>
  Trend axis: this is where you can change the trend direction to be 'High is good' or 'Low is good' and colours can be changed.<br>
  Date: to include a label to show the latest date in the KPI visual.<br>
![PBI_20_kpi](../../images/PBIImages/PBI_20_kpi.png)<br>
In the example above, the KPI is showing the % which is based on the last data point in the visual. e.g. if the trend field is the date, then the % relates to the performance of the last date. The date can be displayed in the format options as described above. In this example the last data point was the 31/03/2025.<br>
The trend line is daily as it is based on daily data.<br>
In this scenario the 'Goal' has been set to 70% (this was created using a measure Target = 0.7)<br>
![PBI_20_kpi_target](../../images/PBIImages/PBI_20_kpi_target.png)<br>
In this instance higher is good, therefore anything above 70% is flagged as green. There is also a tick to show that the target has been met or exceeded.
    
---
### Exercise 1: 
Create a new measure of your choice, using an aggregate function, stating at least 1 condition.
e.g. average length of stay, excluding 0 day length of stays. 

````{dropdown} Solution
![B6_ex1](../../images/PBIImages/B6_ex1.png)
````

### Exercise 2: Create groups and hierarchies. 

Create a group to show a date field or integer field as a group using 'Group type' of 'Bin'
e.g. LoS in bins of 7days.

````{dropdown} Solution
![B6_ex2](../../images/PBIImages/B6_ex2.png)
````

### Exercise 3: Implement row level security
Restrict access for a user to only view information for their services (include at least 2 services).
````{dropdown} Solution
![B6_ex3](../../images/PBIImages/B6_ex3.png)
````

### Stretch exercise

A service group manager has requested a report on activity figures for their service group, to provide drill down to service level which shows detail of at least 2 KPI's. They would like this information to be updated weekly.<br>

a) Advise what would be the most appropriate tool and why, plus any further questions you may need to ask the user.

b) Create this report using an activity dataset of your choice, for 1 service group, with KPI's of your choice.


````{dropdown} Solution
Power Bi would be the most appropriate tool for the reasons mentioned: 
* Filters/Drilldown.
* A regular report with weekly updates.
* Further information required: 
  Does this report need to be restricted?
  Does this report need to be exported?


1. Create a page in the report for your main table/chart. 
e.g. activity numbers by service. Service must be a part of this visual in order for the drill down to work.
2. Create a new page in the report and name appropriately, in the 'Visualizations' pane, go to the drill down options and drag in the field that will be the filter for the drilldown. e.g. Service.
3. In this page, create the visualisations for the drill down, containing the 2 KPIs. (Service does not need to feature in these KPIs)
![B6_ex4](../../images/PBIImages/B6_ex4.png)
4. Go back to the main page of the report, right click on a datapoint within a visual and select 'Drillthrough' and select the drill though page that has just been created.
![B6_ex4_2](../../images/PBIImages/B6_ex4_2.png)
````

## Reflection

Take a few moments to think about how the concepts in this chapter relate to your current work and development goals.

Consider the following questions:

1. What is the difference between a measure and a calculated column, and when would you use each?<br>
2. How could DAX functions help solve reporting challenges in your own data?<br>
3. How can you identify datasets that would benefit from hierarchies?<br>
4. Why is row level security important?<br>
5. What data within the organisation might require different levels of access for different users?<br>
6. How can bookmarks make your reports more intuitive and interactive for users?<br>
7. What makes an effective KPI?<br>

---

## Summary

This chapter has covered the key skills required to develop advanced Power BI reports and dashboards. You have explored how to create DAX measures and calculated columns to perform complex calculations, organise data using groups and hierarchies, enhance report interactivity through bookmarks and drill-through functionality, and implement Row-Level Security to protect sensitive information and manage user access.


You should now be able to:

* Advise if Power BI is most appropriate tool to use.
* Create and apply DAX measures and calculated columns using functions such as SUM and CALCULATE.
* Build and manage groups and hierarchies to improve data analysis and report usability.
* Implement Row-Level Security to restrict data access based on user roles. 
* Use bookmarks and drill-through features to create interactive and dynamic reporting experiences.
* Develop KPI indicators to present key business metrics.
