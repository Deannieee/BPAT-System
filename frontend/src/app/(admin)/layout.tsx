// app/user-profile/layout.tsx

import AdminNavbar from "@/components/layout/AdminNavbar"

export const metadata = {
    title: "AAI - BPAT",
    description: "Admin - Behavioral and Performance Assessment Test System",
};
export default function AdminLayout({
    children,
}: {
    children: React.ReactNode
}) {
    return (
        <section className="flex min-h-screen">
            {/* Add your user Navbar or Sidebar here */}
            <aside className="w-64 border-r bg-white">
                <AdminNavbar />
            </aside>

            <main className="bg-[#F0F0F0] flex-1 p-6!">
                {children}
            </main>
        </section>
    )
}