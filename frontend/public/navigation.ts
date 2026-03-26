// To be changed based on the database
export const ROLE_ROUTES = {
  SUPER_ADMIN: 1,
  ADMIN: 2,
  USER: 3,
};

export const SIDEBAR_LINKS = {
  [ROLE_ROUTES.SUPER_ADMIN]: [
    
    { label: "Dashboard", href: "/dashboard" },
    { label: "Activity Logs", href: "/activity-logs" },
    { label: "Archives", href: "/archives" },
    { label: "Report Generation", href: "/report-generation" },
    { label: "Evaluation", href: "/s-admin-evaluation" },
    { label: "Evaluation Management", href: "/s-admin-evaluation-management" },
    { label: "User Management", href: "/s-admin-user-management" },
    { label: "Profile", href: "/s-admin-profile" },
  ],
  [ROLE_ROUTES.ADMIN]: [
    { label: "Home", href: "/admin-home" },
    { label: "Evaluation", href: "/admin-evaluation" },
    { label: "Evaluation Management", href: "/admin-evaluation-management" },
    { label: "User Management", href: "/admin-user-management" },
    { label: "Profile", href: "/admin-profile" },
  ],
  [ROLE_ROUTES.USER]: [
    { label: "Home", href: "/home" },
    { label: "Co-Worker Evaluation", href: "/evaluation" },
    { label: "Profile", href: "/admin-profile" },
  ],
};

export const NAV_ITEMS = {
  SUPER_ADMIN: [
    { label: "Dashboard", href: "/super-admin/dashboard" },
    { label: "Evaluation", href: "/s-admin-evaluation" },
    { label: "Evaluation Management", href: "/s-admin-evaluation-management" },
    { label: "User Management", href: "/s-admin-user-management" },
    { label: "Report Generation", href: "/report-generation" },
    { label: "Activity Logs", href: "/activity-logs" },
    { label: "Archives", href: "/archives" },
    // { label: "Log Out", href: "/logout" },
  ],
  MODERATOR: [
    { label: "Home", href: "/admin/home" },
    { label: "Evaluation", href: "/admin-evaluation" },
    { label: "Evaluation Management", href: "/admin-evaluation-management" },
    { label: "User Management", href: "/admin-user-management" },
    // { label: "Log Out", href: "/logout" },
  ],
  USER: [
    { label: "Home", href: "/user/home" },
    { label: "Co-Worker Evaluation", href: "/evaluation" },
    // { label: "Log Out", href: "/logout" },
  ],
};
