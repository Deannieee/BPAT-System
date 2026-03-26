// app/s-admin-profile/layout.tsx
"use client";

import { usePathname } from "next/navigation";
import SuperAdminAssessmentHeader from "@/components/layout/SuperAdminAssessmentHeader";
import SuperAdminNavbar from "@/components/layout/SuperAdminNavbar"

export default function SuperAdminLayout({
    children,
}: {
    children: React.ReactNode
}) {
    const pathname = usePathname();

    // 1. Sidebar Logic: Show in assessment-home and user-home. 
    // Hide when the user is actually taking the peer, performance, or behavioral assessments.
    const hideSidebarPaths = [
        "/s-admin/peer-assessment-home",
        "/s-admin/performance-assessment-questions",
        "/s-admin/behavioral-assessment-questions"
    ];

    const showSidebar = !hideSidebarPaths.some(path => pathname.startsWith(path));

    // 2. Assessment Header Logic: Show only during the actual assessment phases
    const showAssessmentHeader = hideSidebarPaths.some(path => pathname.startsWith(path));

    return (
        <section className="flex min-h-screen">
            {/* Add your user Navbar or Sidebar here */}
            {showSidebar && (
                <aside className="hidden md:block w-64 border-r bg-white shrink-0">
                    <SuperAdminNavbar />
                </aside>
            )}


            <div className="flex flex-col flex-1 min-w-0">
                {/* Assessment Header - Visible during active testing */}
                {showAssessmentHeader && <SuperAdminAssessmentHeader />}

                <main className="bg-[#F0F0F0] flex-1 p-6!">
                    {/* Optional Mobile Toggle for Sidebar */}
                    {showSidebar && (
                        <button className="md:hidden mb-4! p-2! bg-white rounded border">
                            Menu
                        </button>
                    )}

                    {children}
                </main>
            </div>
        </section>
    )
}