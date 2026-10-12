# Band 4 Power BI

## Overview

Power BI is Microsoft's business intelligence and data visualisation platform that helps organisations to turn raw data into meaningful insights. It allows users to connect to data from multiple sources, analyse information, and create interactive reports and dashboards that support better decision-making.

---

## Learning Objectives

By the end of this chapter, the learner should be able to:

* Connect to the required data source and successfully test data connections in Power BI.
* Identify and verify that the correct version of Power BI is being used.
* Locate and explain the purpose of the dashboard template designed for your team.
* Monitor, review, and manage scheduled data refresh processes.
* Describe when a Power BI dashboard is the most appropriate reporting solution.
* Manage and review Power BI security settings and user permissions.
* Upload and download Power BI dashboards to and from the Power BI Service/server.
* Apply best practices for maintaining and administering Power BI dashboards.
  
---

## Prerequisites

* Understand basic computer file navigation.
* Have the latest version of Power BI Desktop installed (also covered below).

---

## Main Content

### PBI-1 Connect to the data source and test a connection

Connect Power BI to a data source and validate the connection to ensure data can be imported and refreshed successfully.

Navigate to the reporting server and locate the Power BI report in question. Select the ellipsis to the right of the Power BI report.

![PBI_1_TestConnection](../PBIImages/PBI_1_TestConnection.png)

* Select Manage -> Data sources

#### Credentials

  ![PBI_1_Credentials](../PBIImages/PBI_1_Credentials.png)

  Add the authentication type, user name and password provided by your line manager.

  * Select Test connection -> Save <br>

  If the couldn't connect error appears:<br>

  ![PBI_1_Couldnotconnect](../PBIImages/PBI_1_Couldnotconnect.png)
  
* Check the data source is available.<br>
  *Confirm the file, database,or server is accessible.*<br>
  
* Verify the credentials.<br>
*In Power BI Desktop, File -> Options and settings -> Data source settings -> Edit Permissions.*<br>
*  Confirm the server and database details.<br>
*Verify the server name and database name.*

*  Check the Power BI version.<br>
*Ensure you are using the latest version of Power BI Desktop.*

*  Check with the data source owner.<br>
*Are permissions in place to access the source? Has the source been renamed or restricted?*

---
### PBI_2 Ensure the correct version of Power BI is used

If Power BI **is not** installed:

* Select windows start button.<br>
Search Software Center.<br>
Search Power BI to find most recent version of Power BI and install.

If Power BI **is** installed:

* Open Power BI Desktop<br>
Select File -> About<br>
Note the version number displayed.

* Select windows start button.<br>
    Search Power BI.<br>
    Compare version with that on Software Centre and update if required.

---

### PBI_3 Explain and find the dashboard template designed for the team

Templates can be found on the Data Reporting Portal. 
* Select Tools & Applications -> Templates -> PowerBI

Select the relevant template and download. Save to your team's shared folder. Confirm the destination with your line manager, if required.

---

### PBI_4 Check and manage the schedule refresh process

Navigate to the reporting server and locate the Power BI report in question. Select the ellipsis to the right of the Power BI report.

![PBI_1_TestConnection](../PBIImages/PBI_1_TestConnection.png)

* Select Manage -> Scheduled refresh

  ![PBI_4_Refresh](../PBIImages/PBI_4_Refresh.png)
  
  To **create**,
  select New-> scheduled refresh plan.

  To **amend** an existing schedule, Edit->Edit schedule,
  complete the relevant fields.

---

### PBI_5 Describe when a Power BI dashboard is appropriate to use

A Power BI dashboard is a good choice when users need to explore, interact with and monitor data. For example:

Operational performance monitoring.<br>
KPIs.<br>
Exploring trends.<br>
SPC monitoring.<br>
Interactive visuals.<br>
Filtering, slicing and drilling down into data.<br>
Real time/near real time metrics.<br>

If the visuals are static, tables, require printing or a scheduled delivery is needed, SSRS/paginated reports may be a better solution.

---

### PBI_6 Manage and review security/permissions

Navigate to the reporting server and locate the Power BI report in question. Select the ellipsis to the right of the Power BI report.

![PBI_1_TestConnection](../PBIImages/PBI_1_TestConnection.png)
* Select Manage -> Security

Customize security.

![PBI_1_TestConnection](../PBIImages/PBI_1_TestConnection.png)

**Confirm**<br>
*Item security is inherited from a parent item. Do you want to apply security settings for this item that are different from those of the parent item?*

* Select Ok if you wish to break the inherited permissions from the folder above. It may be that users that have access to the folder should not have access to an individual report.

* Check that the groups, and/or users within the security list should have access to view the report.

Select **Add** group or user to add permissions.<br>

Grant the appropriate level of access for the group or user. For users that need to view the report only, select 'Browser'.

Select the checkbox -> **Delete** to remove the group or user.

**Checking permissions is particulary important when the report contains patient identifiable data (PID) and/or personally identifiable information (PII).**

**Check with your line manager which AD groups should have access to your Power BI dashboard. Permission should be granted for individuals, or groups, that should have access, and removed for those that should not.**

There are a number of admin AD groups that should have access to the dashboards regardless of whether they contain PID and/or PII.

It is possible to inherit permissions from the folder above. 

![PBI_6_InheritPermissions](../PBIImages/PBI_6_InheritPermissions.png)

---

### PBI-7 Upload/download Power BI dashboard onto the Power BI server

**Upload**

To upload a dashboard from your team's shared folder, open the reporting server.

* Select Upload

![PBI_7_Upload](../PBIImages/PBI_7_Upload.png)

Locate the Power BI dashboard.

**Download**

To download a dashboard from the reporting server, select the ellipsis to the right of the Power BI report that you wish to download.

![PBI_7_Download](../PBIImages/PBI_7_Download.png)

* Select Download -> Save as

Choose the location of your team's shared folder.

## Exercises

Ask your line manager to upload some test dashboards in a development area before starting these exercises.

### Exercise 1: Security Review

Several users require access to a dashboard. Review the security permissions and add the relevant users.
<br>

````{dropdown} Solution
    
* Locate dashboard on the reporting server.<br>
* Review current user permissions by selecting Manage -> Security.<br>
* Consider whether the report should continue to have the same permissions as the parent folder.<br>
* Email current users to ask if they still require access.<br>
* Should the AD groups have access to the report?<br>
* Remove users who no longer require access by selecting 'Customize security', select relevant users and delete.<br>
* Grant access by 'Add group or user'. Consider whether the user already belongs in an AD group already assigned to that report.<br>
* Check whether they should be added to that AD group. Ask your line manager who to contact, if unsure.<br>
*  Add the user or group and assign the appropriate role. Check with your line manager, if you are unsure.

````

### Exercise 2: Create a scheduled refresh on a published report.

A colleague has recently uploaded a Power BI dashboard and has asked you to create a scheduled refresh.
<br>

````{dropdown} Solution
    
* Navigate to the dashboard on the reporting server.<br>
* Select the elipsis to the right of the report.<br>
* Manage -> Scheduled refresh -> New scheduled refresh plan.<br>
* Edit schedule and complete the schedule details. Apply.<br>

````

### Exercise 3: Download and upload a report

A colleague has asked you to change the font of the chart titles in a report so they are consistent.
<br>

````{dropdown} Solution

* Navigate to the dashboard on the reporting server.<br>
* Select the elipsis to the right of the report.<br>
* Download.<br>
* Save to shared folder.<br>
* Amend report.<br>
* Navigate to the folder on the reporting server.<br>
* Upload.<br>
* Overwrite existing report.<br>
* Double check the data sources, scheduled refresh and security.<br>

````

### Stretch Exercise: 

Conduct a review of your team dashboards. Produce a summary outlining actions taken to review the connections, performance, refresh schedules and security. Record issues identified, and recommendations for future dashboard management. 

## Reflection

Take a few moments to think about how the concepts in this chapter relate to your current work and development goals.

Consider the following questions:

1. How do you ensure that a Power BI data source connection has been configured and tested successfully?<br>
2. Why is it important to verify that you are using the correct version of Power BI?<br>
3. How does your team's dashboard template support consistency and reporting standards?<br>
4. What steps do you take to monitor and troubleshoot scheduled data refreshes?<br>
5. When would a Power BI dashboard be a more appropriate solution than other reporting tools?<br>
6. How do security settings and user permissions help protect data in Power BI, and have these been reviewed recently?<br>
7. What is the process for publishing, uploading, or downloading dashboards?<br>
8. Which Power BI administration and maintenance best practices do you currently follow, and what could you improve?

## Summary

This chapter covered the key skills required to manage and maintain Power BI dashboards, including data connections, refresh schedules, security, and publishing. It also focuses on using dashboard templates, following best practices, and understanding when Power BI is the most suitable reporting solution.

You should now be able to:

* Connect to the required data source and successfully test data connections in Power BI.
* Identify and verify that the correct version of Power BI is being used.
* Locate and explain the purpose of the dashboard template designed for your team.
* Monitor, review, and manage scheduled data refresh processes.
* Describe when a Power BI dashboard is the most appropriate reporting solution.
* Manage and review Power BI security settings and user permissions.
* Upload and download Power BI dashboards to and from the Power BI Service/server.
* Apply best practices for maintaining and administering Power BI dashboards.


