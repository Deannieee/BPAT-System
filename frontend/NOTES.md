# FRONTEND DOCUMENTATION

## Description

This documentation covers the frontend architecture and structure of the AAI-BPAT-SYSTEM application. It includes information about component organization, UI libraries, and best practices for frontend development. The frontend is built using modern web technologies and follows a modular component-based approach for maintainability and reusability.

## File Paths

<b><i>frontend/app</i></b>

- Stores all the CONTAINER layouts for the application.
- Each page directory inside contains groups (all the folders with ()). each contains the features and only one page.tsx file, which ONLY calls the contents from the frontend/src/app/components.
- There are layout.tsx files that varies depends on the pages.
- The system is accessed primarily through these pages: register, login, dashboard, sign-up, and forgot-password. They appear first at the root level, then can have nested directories.

<b><i>Routes</i></b>

### Super Admin or Admin

- Landing page
  http://localhost:3000/
- Login page
  http://localhost:3000/admin-login
- Dashboard
  http://localhost:3000/dashboard
- Assessment
  http://localhost:3000/s-admin/assessment-home
- Peer Assessment Home
  http://localhost:3000/s-admin/peer-assessment-home
- Peer Behavioral Assessment
  http://localhost:3000/s-admin/behavioral-assessment-questions
- Peer Performance Assessment
  http://localhost:3000/s-admin/performance-assessment-questions
  Personal Behavioral Assessment

Personal Performance Assessment

User Management

- http://localhost:3000/s-admin-user-management
- Evaluation Management
  http://localhost:3000/s-admin-evaluation-management
- Report Generation
  http://localhost:3000/report-generation
- Archives
  http://localhost:3000/archives
- Activity Logs
  http://localhost:3000/activity-logs
- Manage Profile
  http://localhost:3000/s-admin/s-admin-profile
- Edit Personal Info
  http://localhost:3000/user/edit-personal-info - Should be s-admin/edit-personal-info. Check routing
- Edit Contact Info
  http://localhost:3000/user/edit-contact-info - Should be s-admin/edit-contact-info. Check routing
- Edit Website Links
  http://localhost:3000/user/edit-website-links - Should be s-admin/edit-websitelinks. Check routing
- Edit Role
  http://localhost:3000/user/edit-employment-info
- Should only appear in s-admin or admin. Check routing

### Admin or Moderator

- Landing page
  http://localhost:3000/
- Login page
  http://localhost:3000/admin-login
- Home
  http://localhost:3000/admin-home
- Assessment
  http://localhost:3000/admin/assessment-home
- Peer Assessment Home
  http://localhost:3000/admin/peer-assessment-home
- Peer Behavioral Assessment
  http://localhost:3000/admin/behavioral-assessment-questions
- Peer Performance Assessment
  http://localhost:3000/admin/performance-assessment-questions
- Personal Behavioral Assessment

- Personal Performance Assessment

- User Management
  http://localhost:3000/admin-user-management
- Evaluation Management
  http://localhost:3000/admin-evaluation-management
- Manage Profile
  http://localhost:3000/admin/admin-profile
- Edit Personal Info
  http://localhost:3000/user/edit-personal-info - Should be admin/edit-personal-info. Check routing
- Edit Contact Info
  http://localhost:3000/user/edit-contact-info - Should be admin/edit-contact-info. Check routing
- Edit Website Links
  http://localhost:3000/user/edit-website-links - Should be admin/edit-website-links. Check routing
- Edit Role
  http://localhost:3000/user/edit-employment-info
- Should only appear in admin or admin. Check routing

### User or Employee

- Home
  http://localhost:3000/user-home
- Assessment
  http://localhost:3000/user/assessment-home
- Peer Assessment Home
  http://localhost:3000/user/peer-assessment-home
- Peer Behavioral Assessment
  http://localhost:3000/user/behavioral-assessment-questions
- Peer Performance Assessment
  http://localhost:3000/user/performance-assessment-questions
- Personal Behavioral Assessment
- Personal Performance Assessment

- Manage Profile
  http://localhost:3000/user/s-admin-profile
- Edit Personal Info
  http://localhost:3000/user/edit-personal-info
- Edit Contact Info
  http://localhost:3000/user/edit-contact-info
- Edit Website Links
  http://localhost:3000/user/edit-website-links

### Guest or Client

- Landing page
  http://localhost:3000/
- Login page
  http://localhost:3000/admin-login
- Home
  http://localhost:3000/admin-home
- Assessment
  http://localhost:3000/admin/assessment-home
- Peer Assessment Home
  http://localhost:3000/admin/peer-assessment-home

<br/>

<b><i>frontend/src/app/components</i></b>

- Stores the forms and frontend components.
- It contains the CONTENTS of the forms, modals, cards, layouts, etc.
- This is CALLED FROM frontend/app.

<br/>

<b><i>frontend/src/components/ui</i></b>

- Stores the installed UI components to be used and customized in the application.

## GitHub Setup
- Refer to this docs: https://docs.google.com/document/d/1BTXgJ6GonRf8MqarwLmMTHjQOFZ2Zp-_V60pUzv4S7w/edit?usp=sharing