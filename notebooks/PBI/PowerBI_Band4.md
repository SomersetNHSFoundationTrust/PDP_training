# Band 4 Power BI

## Overview

Power BI is Microsoft's business intelligence and data visualisation platform that helps organisations to turn raw data into meaningful insights. It allows users to connect to data from multiple sources, analyse information, and create interactive reports and dashboards that support better decision-making.

Effective Power BI dashboard administration ensures that reports remain accurate, secure, accessible, and aligned with organisational requirements. Administrators are responsible for managing data connections, maintaining refresh schedules, controlling user access, and following best practices to support reliable reporting and decision-making.

By the end of this topic, learners will understand how to manage and maintain Power BI dashboards throughout their lifecycle, from connecting to data sources and publishing reports to monitoring performance and administering security settings.

---

## Learning Objectives

By the end of this chapter, the learner should be able to:

* Connect to the required data source and successfully test data connections in Power BI.
* Identify and verify that the correct version of Power BI is being used.
* Locate and explain the purpose of the dashboard template designed for your team.
* Monitor, review, and manage scheduled data refresh processes.
* Describe when a Power BI dashboard is the most appropriate reporting solution.
* Manage and review Power BI security settings and user permissions.
* Upload and download Power BI dashboards to and from the Power BI reporting server.
* Apply best practices for maintaining and administering Power BI dashboards.
  
---

## Prerequisites

* Understand basic computer file navigation.
* Have the latest version of Power BI Desktop installed (also covered below).

---

## Main Content

### PBI-1 Connect to the data source and test a connection

Connecting to a data source is the first step in building a Power BI report. It allows Power BI to retrieve data from external systems so that it can be analysed, transformed, and visualised.

#### The reporting server

The reporting server is where Power BI and paginated reports are organised and published. 'DashboardsInDevelopment' contain subfolders for each team and is an area to work on draft reports that are being written, edited, or reviewed. 'PublishedDashboards' also contain subfolders for each team and is where finalised reports are stored and user permissions are granted. Your line manager will grant access by adding you to the relevant AD groups.

#### Connect Power BI to a data source 

Connect Power BI to a data source and validate the connection to ensure data can be imported and refreshed successfully.

#### To check the data source of a published report:

![PBI_1_TestConnection](../../images/PBIImages/PBI_1_TestConnection.png)



1. Ask your line manager for details of the reporting server URL.
2. Navigate to the reporting server and locate the Power BI report in question. 
3. Select the ellipsis to the right of the Power BI report.
4. Select Manage -> Data sources.

#### To add a data source to a new Power BI dashboard:

Follow chapter 'PBI-7 Upload/download Power BI dashboard onto the Power BI server'.
Then steps 1 - 4 above.

#### Credentials

![PBI_1_Credentials](../../images/PBIImages/PBI_1_Credentials.png)

1. Add the authentication type, user name and password provided by your line manager.
2. Select Test connection -> Save .<br>

#### Troubleshooting

If the 'Couldn't connect' error appears:<br>

![PBI_1_Couldnotconnect](../../images/PBIImages/PBI_1_Couldnotconnect.png)
  
1. Check the data source is available.<br>
2. Confirm the file, database, or server is accessible.<br>  
3. Verify the credentials.<br>
4. In Power BI Desktop, File -> Options and settings -> Data source settings -> Edit Permissions.<br>
5. Confirm the server and database details.<br>
6. Verify the server name and database name.
7. Check the Power BI version. Ensure you are using the latest version of Power BI Desktop.
8. Check with the data source owner. Are permissions in place to access the source? Has the source been renamed or restricted?

If the 'Save' button is greyed out:

![PBI_1_Save](../../images/PBIImages/PBI_1_Save.png)

1. Power BI does not think anything has changed, so there is nothing to save. Clear and re-enter the credentials.
2. Review all data source credentials for reports with multiple data sources.
3. Check that the user name has the necessary permissions to access the data source.
---
### PBI-2 Ensure the correct version of Power BI is used

Using the correct version of Power BI is important because different versions may have different features, security updates, and levels of compatibility with reports and data sources.

* Access to the Latest Features<br>
*Microsoft regularly releases new Power BI functionality, including new visualisations, enhanced DAX functions and better accessibility and usability features. Using an older version may mean these features are unavailable.*

*  Report Compatibility<br>
*Reports created in newer versions of Power BI Desktop may not work correctly in older versions. This can result in missing visualisations, unsupported features and errors.*

*  Security and Stability<br>
*Updates frequently include security patches, bug fixes and performance improvements.*

*  Consistent User Experience
  
#### If Power BI is not installed:

1. Select windows start button.<br>
2. Search Software Center.<br>
3. Search Power BI to find most recent version of Power BI and install.

#### If Power BI is installed:

1. Open Power BI Desktop<br>
2. Select File -> About<br>
3. Note the version number displayed.
4. Select windows start button.<br>
5. Search Power BI.<br>
6. Compare version with that on Software Centre and update if required.

---

### PBI-3 Explain and find the dashboard template designed for the team

Using team branding and templates in Power BI helps create reports that are consistent, professional, and easier for users to understand.

A Team Template:

* Creates a Consistent Look and Feel<br>
*When everyone uses the same templates, colours, fonts, logos, and layouts reports look professional.<br>
Users can easily recognise reports produced by the team.<br>
Navigation and interpretation become more intuitive.<br>*

* Supports Organisational Branding<br>
*Reinforces the team and organisation's identity by using approved colours and logos.*

* Improves User Experience<br>
*When reports follow a standard design, users know where to find information.<br>
Similar reports are easier to compare.<br>
Less time is spent learning how to use different reports.*

* Makes Collaboration Easier<br>
*When multiple analysts work on reports, the same standards are followed.<br>
Development is more efficient.<br>
Handover and maintenance become simpler.*

Power BI templates can be found on the Data Reporting Portal. 

1. Navigate to the Data Reporting Portal. 
1. Select Tools & Resources (in the horizontal navigation bar) -> Templates -> PowerBI. 
2. Select the relevant template and download.
3. Save to your team's shared folder. Confirm the destination with your line manager, if required.

---

### PBI-4 Check and manage the schedule refresh process

Scheduled refresh ensures that Power BI reports and dashboards are updated with the latest data from their source systems. Regularly checking and managing this process is essential to maintain accurate, reliable, and timely reporting.

Checking and managing scheduled refreshes in Power BI:

* Ensures data is up to date<br>
* Maintains report accuracy<br>
* Identifies problems early e.g. changes to data sources, invalid credentials<br>
* Supports business operations<br>
* Improves user confidence<br>
* Helps meet reporting requirements<br>

1. Navigate to the reporting server and locate the Power BI report in question. 
2. Select the ellipsis to the right of the Power BI report.

![PBI_1_TestConnection](../../images/PBIImages/PBI_1_TestConnection.png)

3. Select Manage -> Scheduled refresh.

  ![PBI_4_Refresh](../../images/PBIImages/PBI_4_Refresh.png)
  
#### Create a new schedule
1. Select New-> scheduled refresh plan.

#### Amend an existing schedule
1. Edit -> Edit schedule.
2. Complete the relevant fields.

---

### PBI-5 Describe when a Power BI dashboard is appropriate to use

A Power BI dashboard is a good choice when users need to explore, interact with and monitor data. For example:

* Operational performance monitoring<br>
* KPIs<br>
* Exploring trends<br>
* SPC monitoring<br>
* Interactive visuals<br>
* Filtering, slicing and drilling down into data<br>
* Real time/near real time metrics<br>

If the visuals are static, tables, require printing or a scheduled delivery is needed, excel or SSRS/paginated reports may be a better solution.

---

### PBI-6 Manage and review security/permissions

Managing and regularly reviewing security permissions ensures that users only have access to the data and reports they need to perform their role. This helps protect sensitive information, maintain compliance, and ensure data is used appropriately.

* Protects sensitive/confidential information<br>
* Supports data governance and compliance<br>
* Reduces the risk of data breaches<br>
* Ensures users see the correct data<br>
* Maintains report integrity<br>
* Supports staff changes<br>

1. Navigate to the reporting server and locate the Power BI report in question.
2. Select the ellipsis to the right of the Power BI report.

![PBI_1_TestConnection](../../images/PBIImages/PBI_1_TestConnection.png)

3. Select Manage -> Security.
4. Customize security.

It is possible to inherit permissions from the folder above. 

![PBI_6_InheritPermissions](../../images/PBIImages/PBI_6_InheritPermissions.png)

![PBI_6_Confirm](../../images/PBIImages/PBI_6_Confirm.png)

5. Select Ok if you wish to break the inherited permissions from the folder above. It may be that users that have access to the folder should not have access to an individual report.
6. Check that the groups, and/or users within the security list should have access to view the report.

### Add a new group or user

Select 'Add group or user' to add permissions.<br>

![PBI_6_Add](../../images/PBIImages/PBI_6_Add.png)

1. Grant the appropriate level of access for the group or user.<br>
2. For users that need to view the report only, select 'Browser'.

### Delete a group or user

Select the checkbox -> Delete to remove the group or user.

![PBI_6_Delete](../../images/PBIImages/PBI_6_Delete.png)

**Checking permissions is particularly important when the report contains patient identifiable data (PID) and/or personally identifiable information (PII).**

**Check with your line manager which AD groups should have access to your Power BI dashboard. Permission should be granted for individuals, or groups, that should have access, and removed for those that should not.**

There are a number of admin AD groups that should have access to the dashboards regardless of whether they contain PID and/or PII. Check with your line manager if you are unsure of the AD group members.

---

### PBI-7 Upload/download Power BI dashboard onto the Power BI server

Uploading and downloading Power BI dashboards and reports helps ensure that reports can be shared, maintained, secured, and updated effectively across an organisation.

Uploading reports:<br>
Enables report sharing and collaboration<br>
Supports scheduled data refreshes<br>
Provides centralised access<br>
Improves security and governance<br>
Allows reports to be downloaded for development and backup<br>
Facilitates version control and maintenance<br>

#### Upload

To upload a dashboard from your team's shared folder:

1. Open the reporting server.
2. Select Upload.

![PBI_7_Upload](../../images/PBIImages/PBI_7_Upload.png)

3. Locate the Power BI dashboard.

#### Download

To download a dashboard from the reporting server, select the ellipsis to the right of the Power BI report that you wish to download.

![PBI_7_Download](../../images/PBIImages/PBI_7_Download.png)

1. Select Download -> Save as.
2. Choose the location of your team's shared folder.

## Exercises

Ask your line manager to upload some test dashboards in a development area before starting these exercises.

### Exercise 1: Security Review

Several users require access to a dashboard. Review the security permissions and add the relevant users.
<br>
````{dropdown} Solution    
* Locate dashboard on the reporting server.<br>
* RReview current user permissions by selecting the ellipsis to the right of the report, then select Manage -> Security.<br>
* Consider whether the report should continue to have the same permissions as the parent folder.<br>
* Email current users to ask if they still require access.<br>
* Should the AD groups have access to the report?<br>
* Remove users who no longer require access by selecting 'Customize security', select relevant users and delete.<br>
* Grant access by 'Add group or user'. Consider whether the user already belongs in an AD group already assigned to that report.<br>
* Check whether they should be added to that AD group. Ask your line manager who to contact, if unsure.<br>
*  Add the user or group and assign the appropriate role. Check with your line manager, if you are unsure.
````

### Exercise 2: Create a scheduled refresh on a published report

A colleague has recently uploaded a Power BI dashboard and has asked you to create a scheduled refresh.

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
* Select the ellipsis to the right of the report.<br>
* Download.<br>
* Save to shared folder.<br>
* Amend report.<br>
* Navigate to the folder on the reporting server.<br>
* Upload.<br>
* Overwrite existing report.<br>
* Double check the data sources, scheduled refresh and security.<br>
````

### Stretch Exercise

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

* Connect to, test, and validate Power BI data sources.
* Understand the importance of using the correct version of Power BI and approved team templates.
* Monitor, review, and manage scheduled data refresh processes.
* Recognise when Power BI dashboards are the most effective reporting solution.
* Manage and review dashboard security, user access, and permissions appropriately.
* Upload, download, and share dashboards through the Power BI reporting server.
* Apply best practices for maintaining, administering, and supporting Power BI dashboards.
* Gain the knowledge required to manage reliable, secure, and effective Power BI reporting solutions.

